# Rejestr decyzji

## 2026-12-08 — wymagania użytkownika

- Nazwa repozytorium: `townloop`, utworzone i podpięte do rozmowy.
- Najpierw wersja cyfrowa; później makieta około 1 × 1 m ze wspólnym rdzeniem.
- 20–30 aut to cała flota, nie liczba pojazdów jednocześnie w ruchu.
- Agent może samodzielnie commitować i pushować; każda zakończona zmiana
  ma zostać zachowana w Git.
- Istotne ustalenia muszą być zapisywane w repozytorium i dostępne z `AGENTS.md`.
- Pages: publikacja po pushu do `main`; użytkownik ustawił źródło GitHub Actions.
- Releases: tworzone po pushu tagu; docelowo aplikacja, firmware, dane makiety,
  druk 3D, schematy i pełna instrukcja uruchomienia w jednej dystrybucji.
- Katalogi nowych dziedzin tworzymy dopiero, gdy są potrzebne.

## 2026-12-08 — wybory organizacyjne asystenta w ramach zlecenia

- `docs/` przechowuje pamięć projektu, `site/` pliki publikowane przez Pages.
- `AGENTS.md` używa standardowej nazwy wielkimi literami.
- Testy i pakowanie infrastruktury używają Python 3 ze standardową biblioteką;
  nie przesądza to języka przyszłej aplikacji ani firmware'u.
- Wczesne tagi tworzą prerelease z jawną listą braków. Dopiero kompletna,
  sprawdzona dystrybucja może być wydaniem stabilnym.
- Prerelease nie zastępuje wymogu kompletności docelowego produktu.

## 2026-12-09 — skille projektowe na zlecenie użytkownika

- Utworzyć `townloop-simulation`, `townloop-hardware`, `townloop-fabrication`
  i `townloop-release` w `.agents/skills/`, zapisać commit i push.
- Po przygotowaniu skilli wracamy do planowania miasta; to zlecenie nie obejmuje
  rozpoczęcia implementacji symulatora ani wyboru technologii.
- Wybór organizacyjny asystenta: krótkie, samodzielne instrukcje z odnośnikami
  do istniejącej dokumentacji, bez dodatkowych pluginów, pustych szablonów
  i powielania narzędzi pakowania. Utrzymać katalog skilli w `docs/SKILLS.md`.
