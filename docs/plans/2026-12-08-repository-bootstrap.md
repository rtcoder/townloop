# Infrastruktura repozytorium — plan

Cel: trwała pamięć projektu, publikacja Pages po zmianie `main` i kompletowanie
paczek przy tagowaniu. Wykonanie bezpośrednio w tej sesji zgodnie ze zleceniem.
Zakres produktu opisuje [PROJECT.md](../PROJECT.md).

1. Zapisać `AGENTS.md`, wymagania, decyzje, stan i propozycje skilli; przenieść
   robocze notatki. Sprawdzić dokumentację i commitować zmianę.
2. Dodać statyczny punkt wejścia `site/index.html` oraz workflow Pages.
3. Dodać kontrakt komponentów wydania, skrypt ZIP/manifest/SHA-256 i instrukcje.
   Testy mają sprawdzać zawartość z wybranego commita, brak plików lokalnych,
   sumy kontrolne, oznaczenie braków i odrzucenie fałszywie kompletnego wydania.
4. Dodać CI dla PR i `main`, release dla wszystkich tagów. Publikować dopiero
   po testach i zbudowaniu paczki; ponowienie nie nadpisuje opublikowanego wydania.
5. Sprawdzić testy, YAML/workflowy, paczkę i diff; commitować i pushować.
   Sprawdzić wynik Actions i Pages. Nie tworzyć sztucznego tagu produkcyjnego.

Komendy: `python3 -m unittest discover -s tests -v`, `git diff --check`,
`python3 scripts/package_release.py --version local-check`.

Ograniczenia: brak gotowych artefaktów produktu; wersje początkowe są prerelease.
Budowanie aplikacji, firmware i eksportów CAD trzeba dopiąć po wyborze ich narzędzi.
