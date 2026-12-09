---
name: townloop-release
description: Use when preparing, validating, publishing, or diagnosing Townloop release bundles, version tags, component manifests, checksums, or release workflow failures. Not for an ordinary commit, push, or Pages-only change.
---

# Townloop — kompletowanie i wydawanie paczek

## Punkt wejścia i zakres

Przeczytaj [AGENTS.md](../../../AGENTS.md), [stan](../../../docs/STATUS.md)
i [zasady wydań](../../../docs/RELEASING.md). Sprawdź aktualne
[komponenty](../../../release/components.json), [packager](../../../scripts/package_release.py)
i [workflow](../../../.github/workflows/release.yml); mają pierwszeństwo przed
poniższym skrótem, jeśli implementacja została świadomie zmieniona.

Rozróżnij lokalne sprawdzenie od publikacji. Zwykła zgoda na commit/push nie jest
poleceniem tworzenia wydania. Gdy użytkownik zleca konkretny release, wykonaj go
w ramach tego zlecenia bez powtórnego pytania o już uzgodnioną publikację.

## Gotowość składników

| Klucz | Co ma zawierać kompletne wydanie |
| --- | --- |
| `controller` | Gotowy panel na komputer/telefon i instrukcję uruchomienia |
| `firmware` | Pliki dla wspieranych płytek, źródła i instrukcję wgrywania |
| `layout` | Mapę, skalę, konfigurację urządzeń i kalibrację |
| `fabrication` | Pliki do druku, edytowalne źródła i parametry |
| `hardware` | Schematy, pinout, zasilanie i BOM |
| `guide` | Montaż i uruchomienie od zera |
| `licensing` | Licencje i pochodzenie wszystkich składników |

`planned` oznacza brak składnika. `available` wymaga konkretnych plików; sam
niepusty plik nie dowodzi jego użyteczności. `bootstrap` zawsze daje prerelease;
`complete` wymaga wszystkich składników. Nie zmieniaj statusu tylko po to,
aby pipeline przeszedł. Obecny packager zbiera pliki z Git i nie kompiluje produktu;
nowy rodzaj artefaktu wymaga właściwego buildu/eksportu i integracji z pakowaniem.

## Lokalne sprawdzenie — z katalogu repozytorium

```sh
git status --short
git diff --check
python3 -m unittest discover -s tests -v
git rev-parse HEAD
python3 scripts/package_release.py --version local-check
python3 -m json.tool dist/manifest.json
(cd dist && shasum -a 256 -c SHA256SUMS)
python3 -m zipfile -t dist/townloop-bundle.zip
python3 -m zipfile -l dist/townloop-bundle.zip
```

To przykład sprawdzenia **HEAD**: niezacommitowana instrukcja nie trafi do ZIP-a.
Porównaj `manifest.commit` z wybranym commitem; dla innej wersji użyj istniejącego
`--ref`. Nie commituj niezwiązanych zmian, aby włączyć je do sprawdzanej paczki.
Sprawdź START-HERE, pliki komponentów i zgodność manifestu z zawartością ZIP-a;
test ZIP/CRC oraz zewnętrzne SHA-256 nie dowodzą kompletności funkcjonalnej.
Na Linuxie odpowiednikiem komendy sum jest `sha256sum --check SHA256SUMS`, także z `dist/`.

## Publikacja i wynik

Po sprawdzeniu uzgodnionej wersji wypchnij jej tag bez przepisywania istniejących
tagów. Push tagu uruchamia workflow: draft, upload kompletu, publikacja. Nie twórz
równoległego release ręcznie. Sprawdź wynik Actions i pobrane załączniki:
ZIP, manifest, sumy oraz zgodność wersji, commita i oznaczenia prerelease.

Przy awarii odczytaj logi i stan release. Wznów poprawiony workflow; niedokończony
draft można dokończyć, opublikowanych plików nie nadpisuj. Powtarzający się błąd
wymaga diagnozy, a korekta opublikowanej zawartości — nowej wersji.
Zgłoś commit/tag, kontrole, listę braków i link do publikacji albo konkretny blocker.
Nie twierdź, że publikacja jest sprawdzona, jeśli wykonano tylko lokalny build.
