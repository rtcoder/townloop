# Townloop — instrukcje dla agentów

## Kontekst każdej sesji

Przed pracą przeczytaj [opis projektu](docs/PROJECT.md), [decyzje](docs/DECISIONS.md)
i [stan prac](docs/STATUS.md). Przy publikacji przeczytaj [zasady wydań](docs/RELEASING.md).
Odpowiadaj po polsku, konkretnie i technicznie. Oddzielaj ustalenia użytkownika od propozycji.

## Uprawnienia i Git

- Użytkownik zezwala na samodzielne commitowanie i pushowanie zmian tego projektu,
  także bezpośrednio do `main`. Nie pytaj ponownie o zwykły commit ani push.
- Każdą zakończoną, logiczną zmianę sprawdź, zapisz w osobnym commicie i wypchnij
  na właściwy branch. Nie odkładaj zmian z całej sesji do jednego wielkiego commita.
- Dokumentację aktualizuj w tym samym commicie co zmiana, której dotyczy.
- Przed commitem sprawdź diff i uruchom adekwatne kontrole. Nie commituj sekretów,
  plików roboczych ani cudzych, niezwiązanych zmian. Nie wykonuj force-pusha ani
  destrukcyjnego resetu bez osobnego polecenia. Nie zmieniaj opublikowanych tagów.
- Po pushu sprawdź workflowy; zgłoś błąd lub brak możliwości weryfikacji.
- Tagi oznaczają celowe wydania, nie każdy commit. Stosuj `vMAJOR.MINOR.PATCH`
  i opcjonalnie `-alpha.N`, `-beta.N`, `-rc.N`.
- Te instrukcje dokumentują zgodę użytkownika; nie zastępują uprawnień systemowych,
  sandboxa ani reguł ochrony repozytorium. Zablokowane operacje zgłaszaj wprost.

## Pamięć projektu

- Ważne wymagania i zakres: `docs/PROJECT.md`.
- Decyzje wraz z datą, źródłem i uzasadnieniem: `docs/DECISIONS.md`.
- Stan, ograniczenia i następny krok: `docs/STATUS.md`.
- Konkretne plany wykonania: `docs/plans/`, tworzone w miarę potrzeb.
- Nie pozostawiaj istotnych ustaleń wyłącznie w czacie. Nie zapisuj przypuszczeń
  jako zatwierdzonych decyzji. Zachowuj historię zmian decyzji.

## Organizacja i publikacja

- `site/` to zawartość GitHub Pages; `docs/` to dokumentacja projektu.
- Nie zakładaj pustych katalogów na zapas. Docelowe obszary opisuje `docs/PROJECT.md`.
- Push do `main` publikuje `site/`; push dowolnego tagu uruchamia wydanie.
- Release ma docelowo zawierać działającą aplikację na komputer/telefon, firmware
  z instrukcją instalacji, dane makiety, modele do druku, schematy, BOM i instrukcję
  montażu/uruchomienia. Źródła nie zastępują gotowych plików użytkowych.
- Aktualizuj `release/components.json`, kroki budowania i test paczki przy dodaniu
  komponentu. Nie oznaczaj planów lub pustych plików jako gotowego komponentu.
- Brakujący składnik musi być jawny w manifeście i opisie prerelease. Wydanie
  kompletne wymaga wszystkich składników i sprawdzenia instrukcji od zera.

## Weryfikacja

- Testy narzędzi repozytorium: `python3 -m unittest discover -s tests -v`.
- Kontrola whitespace: `git diff --check`.
- Budowa paczki z ostatniego commita: `python3 scripts/package_release.py --version local-check`.
- Po wyborze stosu aplikacji dodaj tutaj rzeczywiste komendy jej budowy i testów.

## Skille projektowe

Dobierz skill do zadania i przeczytaj jego `SKILL.md` przed pracą. Nie ładuj
wszystkich czterech do każdej zmiany. Gdy katalog skilli sesji ich nie pokazuje,
można odczytać je bezpośrednio przez poniższe ścieżki.

- [townloop-simulation](.agents/skills/townloop-simulation/SKILL.md) — ruch, trasy,
  harmonogramy, zdarzenia i testy symulacji.
- [townloop-hardware](.agents/skills/townloop-hardware/SKILL.md) — elektronika,
  firmware, zasilanie, komunikacja i kalibracja.
- [townloop-fabrication](.agents/skills/townloop-fabrication/SKILL.md) — modele,
  wymiary, tolerancje, eksport i weryfikacja druku.
- [townloop-release](.agents/skills/townloop-release/SKILL.md) — paczki, kompletność,
  tagi i publikacja wydań; nie zwykły commit/push ani sama strona Pages.

Skille są instrukcjami pracy, nie dowodem, że opisane komponenty już istnieją.
Aktualny zakres i rozstrzygnięte technologie sprawdzaj w dokumentacji projektu.
