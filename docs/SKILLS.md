# Skille dla Townloop

Utworzone 2026-12-09 na zlecenie użytkownika. Każdy skill jest osobnym,
samodzielnym `SKILL.md` w `.agents/skills/`; nie wymaga prywatnych ścieżek autora
ani zainstalowanych pluginów z jego sesji.

| Skill | Kiedy używać |
| --- | --- |
| [townloop-simulation](../.agents/skills/townloop-simulation/SKILL.md) | Ruch, trasy, harmonogramy, zdarzenia i powtarzalne scenariusze |
| [townloop-hardware](../.agents/skills/townloop-hardware/SKILL.md) | Elektronika, firmware, zasilanie, protokoły i kalibracja |
| [townloop-fabrication](../.agents/skills/townloop-fabrication/SKILL.md) | Modele do produkcji, jednostki, tolerancje i sprawdzenie eksportów |
| [townloop-release](../.agents/skills/townloop-release/SKILL.md) | Kompletowanie, kontrola i publikacja paczki wydania |

Dobieraj je do zadania zamiast uruchamiać wszystkie naraz. Instrukcje są
podlinkowane z `AGENTS.md`, więc można odczytać je bezpośrednio nawet wtedy,
gdy interfejs bieżącej sesji jeszcze nie pokazuje nowych skilli.

Przykłady zadań:

- „Użyj townloop-simulation do zaprojektowania testu objazdu zablokowanej ulicy”.
- „Użyj townloop-hardware do przygotowania kontraktu sterowania pierwszym autem”.
- „Użyj townloop-fabrication do sprawdzenia modelu koła przed eksportem”.
- „Użyj townloop-release do lokalnego sprawdzenia paczki, bez publikacji”.

Skille nie wybierają za użytkownika stosu aplikacji, płytek, skali ani mechaniki.
Zawierają kryteria pracy i odbioru; aktualne decyzje nadal mieszkają w `docs/`.
Sprawdzenie plików nie zastępuje testu na fizycznym sprzęcie ani próbnego wydruku.
Zgoda na commit/push nie uruchamia automatycznie tagowania i tworzenia release.

Ogólne skille środowiska można stosować dodatkowo, gdy są dostępne i pasują do
zadania, ale te cztery nie wymagają ich jako zależności.
