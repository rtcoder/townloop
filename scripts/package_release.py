#!/usr/bin/env python3
"""Package an exact Git snapshot; generated product builds will be added later."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import zipfile


REQUIRED = {"controller", "firmware", "layout", "fabrication", "hardware", "guide", "licensing"}


def build(version, ref, output):
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", ref + "^{commit}"], text=True,
    ).strip()
    archive = subprocess.check_output(["git", "archive", "--format=zip", commit])
    with zipfile.ZipFile(io.BytesIO(archive)) as source:
        files = {entry.filename: source.read(entry) for entry in source.infolist() if not entry.is_dir()}
        attributes = {entry.filename: entry.external_attr for entry in source.infolist()}
    config = json.loads(files["release/components.json"])
    stage = config["stage"]
    if stage not in {"bootstrap", "complete"}:
        raise ValueError(f"Unknown release stage: {stage}")
    components = config["components"]
    undeclared = REQUIRED - components.keys()
    if undeclared:
        raise ValueError("Undeclared required components: " + ", ".join(sorted(undeclared)))
    for name, component in components.items():
        status = component["status"]
        if status not in {"planned", "available"}:
            raise ValueError(f"Invalid status for {name}: {status}")
        if status == "available":
            paths = component["files"]
            if not paths or any(not files.get(path) for path in paths):
                raise ValueError(f"Component {name} requires existing, nonempty files")
    missing = sorted(name for name in REQUIRED if components[name]["status"] != "available")
    if stage == "complete" and missing:
        raise ValueError("Missing required components: " + ", ".join(missing))
    prerelease = stage != "complete" or "-" in version
    notice = (
        "To wydanie rozwojowe, nie kompletny zestaw do uruchomienia makiety.\n"
        if stage != "complete" else "Wszystkie wymagane komponenty zadeklarowano jako dostępne.\n"
    )
    missing_text = ", ".join(missing) or "brak"
    start = f"# Townloop — {version}\n\n{notice}\nCommit: `{commit}`\n\n"
    if stage != "complete":
        start += (
            f"Brakujące komponenty: {missing_text}.\n\n"
            "Zacznij od README.md, docs/PROJECT.md i docs/RELEASING.md.\n"
            "Manifest zawiera spis plików, SHA-256 i ścieżki do dostępnych składników.\n"
            "Nie traktuj niekompletnych komponentów jako gotowego zestawu do instalacji.\n"
        )
    else:
        start += "Instrukcja uruchomienia znajduje się w plikach komponentu guide w manifest.json.\n"
    files["START-HERE.md"] = start.encode("utf-8")
    manifest = {
        "schema_version": 1,
        "version": version,
        "commit": commit,
        "stage": stage,
        "prerelease": prerelease,
        "missing_components": missing,
        "components": components,
        "files": [
            {"path": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
            for name, data in sorted(files.items())
        ],
    }
    manifest_bytes = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    files["manifest.json"] = manifest_bytes
    output.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output / "townloop-bundle.zip", "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for name, data in sorted(files.items()):
            # Fixed ZIP metadata makes repeated builds from the same commit reproducible.
            entry = zipfile.ZipInfo("townloop/" + name, date_time=(2020, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = attributes.get(name) or (0o100644 << 16)
            bundle.writestr(entry, data)
    (output / "manifest.json").write_bytes(manifest_bytes)
    checksums = "".join(
        hashlib.sha256((output / name).read_bytes()).hexdigest() + "  " + name + "\n"
        for name in ("townloop-bundle.zip", "manifest.json")
    )
    (output / "SHA256SUMS").write_text(checksums, encoding="utf-8")
    (output / "release-notes.md").write_text(
        f"{notice}\nCommit: `{commit}`\n\nBrakujące komponenty: {missing_text}.\n\n"
        "Pobierz **townloop-bundle.zip**, zweryfikuj SHA256SUMS i otwórz START-HERE.md.\n"
        "Automatyczne archiwa Source code z GitHub nie zastępują tej paczki.\n",
        encoding="utf-8",
    )
    print(json.dumps({"commit": commit, "prerelease": prerelease, "missing_components": missing}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()
    try:
        build(args.version, args.ref, args.output)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
