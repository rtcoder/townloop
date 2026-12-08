import hashlib
import json
import stat
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/package_release.py"
COMPONENTS = ("controller", "firmware", "layout", "fabrication", "hardware", "guide", "licensing")


class PackageReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Release test")
        self.git("config", "user.email", "test@example.invalid")
        self.config = {
            "stage": "bootstrap",
            "components": {name: {"status": "planned", "files": []} for name in COMPONENTS},
        }
        (self.repo / "release").mkdir()
        (self.repo / "README.md").write_text("committed content\n", encoding="utf-8")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, stderr=subprocess.PIPE).decode().strip()

    def commit(self):
        (self.repo / "release/components.json").write_text(json.dumps(self.config), encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def build(self, version="v0.1.0", ref="HEAD"):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--version", version, "--ref", ref],
            cwd=self.repo, capture_output=True, text=True,
        )

    def manifest(self):
        return json.loads((self.repo / "dist/manifest.json").read_text())

    def complete_fixture(self):
        self.config["stage"] = "complete"
        for name in COMPONENTS:
            filename = f"{name}.txt"
            (self.repo / filename).write_text(f"fixture artifact for {name}\n")
            self.config["components"][name] = {"status": "available", "files": [filename]}

    def test_bootstrap_packages_commit_not_dirty_or_untracked_files(self):
        commit = self.commit()
        (self.repo / "README.md").write_text("uncommitted edit")
        (self.repo / ".env").write_text("LOCAL_SECRET=never-publish")
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = self.manifest()
        self.assertEqual(manifest["commit"], commit)
        self.assertTrue(manifest["prerelease"])
        self.assertEqual(set(manifest["missing_components"]), set(COMPONENTS))
        with zipfile.ZipFile(self.repo / "dist/townloop-bundle.zip") as bundle:
            self.assertEqual(bundle.read("townloop/README.md"), b"committed content\n")
            self.assertNotIn("townloop/.env", bundle.namelist())
            self.assertIn(b"firmware", bundle.read("townloop/START-HERE.md"))
            self.assertEqual(json.loads(bundle.read("townloop/manifest.json")), manifest)
            self.assertEqual(
                {"townloop/" + entry["path"] for entry in manifest["files"]},
                set(bundle.namelist()) - {"townloop/manifest.json"},
            )
            for entry in manifest["files"]:
                self.assertEqual(hashlib.sha256(bundle.read("townloop/" + entry["path"])).hexdigest(), entry["sha256"])
        for line in (self.repo / "dist/SHA256SUMS").read_text().splitlines():
            digest, name = line.split("  ")
            self.assertEqual(hashlib.sha256((self.repo / "dist" / name).read_bytes()).hexdigest(), digest)

    def test_complete_rejects_missing_components_without_producing_bundle(self):
        self.config["stage"] = "complete"
        self.commit()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing required components", result.stderr)
        self.assertFalse((self.repo / "dist/townloop-bundle.zip").exists())

    def test_preserves_executable_mode_and_symbolic_link(self):
        launcher = self.repo / "launch.sh"
        launcher.write_text("#!/bin/sh\nexit 0\n")
        launcher.chmod(0o755)
        (self.repo / "readme-link").symlink_to("README.md")
        self.commit()
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        with zipfile.ZipFile(self.repo / "dist/townloop-bundle.zip") as bundle:
            self.assertEqual(bundle.getinfo("townloop/launch.sh").external_attr >> 16 & 0o777, 0o755)
            self.assertTrue(stat.S_ISLNK(bundle.getinfo("townloop/readme-link").external_attr >> 16))
            self.assertEqual(bundle.read("townloop/readme-link"), b"README.md")

    def test_available_requires_existing_nonempty_files(self):
        for files in ([], ["missing.bin"], ["empty.bin"]):
            with self.subTest(files=files):
                (self.repo / "empty.bin").write_bytes(b"")
                self.config["components"]["firmware"] = {"status": "available", "files": files}
                self.commit()
                result = self.build()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("firmware", result.stderr)

    def test_missing_component_declaration_is_an_error(self):
        del self.config["components"]["firmware"]
        self.commit()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("firmware", result.stderr)

    def test_complete_stable_and_prerelease_tags(self):
        self.complete_fixture()
        self.commit()
        for version, expected in (("v1.0.0", False), ("v1.0.0-rc.1", True)):
            with self.subTest(version=version):
                result = self.build(version)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.manifest()["prerelease"], expected)
                self.assertEqual(self.manifest()["missing_components"], [])

    def test_explicit_ref_and_repeat_build_are_reproducible(self):
        first = self.commit()
        (self.repo / "README.md").write_text("next commit")
        self.commit()
        result = self.build(ref=first)
        self.assertEqual(result.returncode, 0, result.stderr)
        before = (self.repo / "dist/townloop-bundle.zip").read_bytes()
        result = self.build(ref=first)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.repo / "dist/townloop-bundle.zip").read_bytes(), before)
        self.assertEqual(self.manifest()["commit"], first)


if __name__ == "__main__":
    unittest.main()
