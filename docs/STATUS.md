# Stan projektu

Aktualizacja: 2026-12-09.

Projekt jest na etapie projektowania. Przygotowano infrastrukturę repozytorium:
instrukcje agentów, trwałą dokumentację, workflow Pages, CI i pakowanie wydań.
Testy lokalne obejmują sumy kontrolne, odtwarzalność paczki, pomijanie lokalnych
zmian i kontrolę kompletności. Workflow release wymaga pierwszego rzeczywistego
tagu do potwierdzenia publikacji na GitHub; nie utworzono testowego wydania.

Aktualny obraz to [wariant 03 — pojemność parkingów](../layouts/concepts/v03/README.md).
Ma 34 ponumerowane miejsca: 12 przy domach, 12 przy warsztacie/sklepie,
6 przy szpitalu i 4 przy policji. Łącznie 30 ogólnych i 4 służbowe.
Duże parkingi mają przelotowe alejki i osobne wjazdy/wyjazdy; przy domach
wydzielono place manewrowe. Zachowano główną sieć ulic, lokalnie zmniejszono
budynki i zieleń. Wariant pozostaje do oceny; poprawność fizycznych skrętów
wymaga wymiarów i możliwości manewrowych przyszłych pojazdów.

Nie istnieją jeszcze aplikacja sterująca, symulator, firmware, wykonywalna mapa,
modele do druku ani schematy. Nie wybrano stosu aplikacji i mechaniki pojazdów.
Strona Pages jest informacją o projekcie, nie symulatorem.

Następny krok: dopracować rozmieszczenie na rzucie na podstawie uwag użytkownika.
Program powstanie po ustaleniu mapy. Docelowy układ cyfrowy i fizyczny ma być wspólny.

Utworzono cztery skille projektowe w `.agents/skills/`: symulacja, elektronika,
modele do druku i wydania. Zakres i odnośniki są w [SKILLS.md](SKILLS.md)
oraz `AGENTS.md`. Ich istnienie nie zmienia etapu implementacji produktu.
