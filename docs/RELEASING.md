# Publikacja strony i wydań

## GitHub Pages

Push do `main` uruchamia `.github/workflows/pages.yml`. Publikowany jest wyłącznie
`site/`, nie całe repozytorium. Źródło Pages w ustawieniach repo: GitHub Actions.
Ręczne uruchomienie workflow jest dostępne dla `main`.

Obecna strona jest informacyjna. Po implementacji aplikacji workflow będzie budował
jej statyczną część do katalogu publikacji, z uwzględnieniem bazowej ścieżki Pages.
GitHub Pages nie uruchamia kontrolera sprzętowego ani backendu.

## Tagi i paczki

Push dowolnego tagu uruchamia `.github/workflows/release.yml`. Zalecane nazwy:
`v0.1.0-alpha.1`, `v0.1.0`, `v1.0.0`. Sam commit/push do `main` nie tworzy release.

Workflow testuje narzędzia, buduje paczkę z dokładnego commita tagu, tworzy draft,
dołącza wszystkie pliki i dopiero publikuje wydanie. Powtórzenie nie nadpisuje
opublikowanego release; niedokończony draft można dokończyć ponowieniem workflow.

Pliki wydania:

- `townloop-bundle.zip`: aktualne źródła repozytorium, dostępne pliki projektu,
  `START-HERE.md` i `manifest.json` wewnątrz katalogu `townloop/`.
- `manifest.json`: wersja, commit, gotowość komponentów i SHA-256 każdego pliku
  paczki oprócz samego manifestu.
- `SHA256SUMS`: sumy ZIP i zewnętrznego manifestu.

`release/components.json` określa składniki i wymagane pliki. Stan `planned`
oznacza brak gotowego składnika. Stan `available` wymaga niepustej listy konkretnych,
niepustych plików z danego commita. Przy `stage: complete` wszystkie wymagane
składniki muszą być dostępne; w przeciwnym razie budowa zostanie przerwana.
Etap `bootstrap` zawsze daje prerelease. Tag z członem po `-` również daje prerelease.

Na obecnym etapie ZIP zawiera dokumentację i infrastrukturę, **nie działający
produkt**. Braki są wypisane w manifeście, instrukcji startowej i opisie release.
Nie zmieniaj etapu na `complete`, dopóki nie zweryfikujesz rzeczywistej kompletności.

## Docelowa dystrybucja

Każde kompletne wydanie ma zawierać:

1. Gotowy panel sterowania na komputer i telefon wraz z instrukcją uruchomienia;
   format (np. web/PWA) jest jeszcze do wyboru.
2. Gotowy firmware dla wspieranych płytek, źródła, konfigurację i instrukcję wgrywania.
3. Dane makiety: mapę, skalę, konfigurację urządzeń i kalibrację.
4. Modele do druku (STL/3MF) oraz edytowalne źródła, orientację i parametry wydruku.
5. Schematy połączeń, pinout, zasilanie i BOM z parametrami zamienników.
6. Instrukcję montażu, instalacji, uruchomienia i sprawdzania działania od zera.
7. Informacje o wersjach, kompatybilności i licencjach wszystkich elementów.

Przy dodawaniu komponentów trzeba rozszerzyć workflow o ich rzeczywiste buildy
i eksporty oraz skrypt o dołączanie powstałych artefaktów. Obecny skrypt pakuje
pliki z Git; **nie kompiluje przyszłej aplikacji, firmware ani CAD**. Nie commitować
binarnych wyników tylko po to, aby ominąć brak kroku budowania.

## Sprawdzenie lokalne

```sh
python3 -m unittest discover -s tests -v
python3 scripts/package_release.py --version local-check
```

Wyniki są w ignorowanym `dist/`. Pakowanie czyta `HEAD`, więc nie obejmuje zmian
niezacommitowanych, plików untracked ani lokalnych sekretów. Można wskazać inny
commit przez `--ref`. Po rozpakowaniu zacznij od `townloop/START-HERE.md`.

## Źródła konfiguracji

- [Oficjalny szablon GitHub Pages](https://github.com/actions/starter-workflows/blob/main/pages/static.yml)
- [GitHub CLI — tworzenie release](https://cli.github.com/manual/gh_release_create)
