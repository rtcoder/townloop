# Stan projektu

Aktualizacja: 2026-12-09.

Projekt jest na etapie projektowania. Przygotowano infrastrukturę repozytorium:
instrukcje agentów, trwałą dokumentację, workflow Pages, CI i pakowanie wydań.
Testy lokalne obejmują sumy kontrolne, odtwarzalność paczki, pomijanie lokalnych
zmian i kontrolę kompletności. Workflow release wymaga pierwszego rzeczywistego
tagu do potwierdzenia publikacji na GitHub; nie utworzono testowego wydania.

Nie istnieją jeszcze aplikacja sterująca, symulator, firmware, dane makiety,
modele do druku ani schematy. Nie wybrano stosu aplikacji i mechaniki pojazdów.
Strona Pages jest informacją o projekcie, nie symulatorem.

Następny krok: wrócić do projektowania miasta — ustalić zakres ingerencji
użytkownika, sposób wizualizacji i pierwszy pionowy wycinek symulacji.

Utworzono cztery skille projektowe w `.agents/skills/`: symulacja, elektronika,
modele do druku i wydania. Zakres i odnośniki są w [SKILLS.md](SKILLS.md)
oraz `AGENTS.md`. Ich istnienie nie zmienia etapu implementacji produktu.
