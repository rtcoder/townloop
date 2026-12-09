# Stan projektu

Aktualizacja: 2026-12-09.

Projekt jest na etapie projektowania. Przygotowano infrastrukturę repozytorium:
instrukcje agentów, trwałą dokumentację, workflow Pages, CI i pakowanie wydań.
Testy lokalne obejmują sumy kontrolne, odtwarzalność paczki, pomijanie lokalnych
zmian i kontrolę kompletności. Workflow release wymaga pierwszego rzeczywistego
tagu do potwierdzenia publikacji na GitHub; nie utworzono testowego wydania.

Aktualny obraz to [wariant 02 — dojazdy](../layouts/concepts/v02/README.md).
Sześć domów D1–D6 ma widoczne podjazdy; warsztat i sklep wspólny plac z wyjazdem
na południe, szpital i policja połączone parkingi z wyjazdem na wschód.
Użytkownik pozytywnie ocenił ogólny układ wariantu 01. Wariant 02 pozostaje do oceny;
widoczne połączenia nie są jeszcze zweryfikowaną geometrią manewrów.

Nie istnieją jeszcze aplikacja sterująca, symulator, firmware, wykonywalna mapa,
modele do druku ani schematy. Nie wybrano stosu aplikacji i mechaniki pojazdów.
Strona Pages jest informacją o projekcie, nie symulatorem.

Następny krok: dopracować rozmieszczenie na rzucie na podstawie uwag użytkownika.
Program powstanie po ustaleniu mapy. Docelowy układ cyfrowy i fizyczny ma być wspólny.

Utworzono cztery skille projektowe w `.agents/skills/`: symulacja, elektronika,
modele do druku i wydania. Zakres i odnośniki są w [SKILLS.md](SKILLS.md)
oraz `AGENTS.md`. Ich istnienie nie zmienia etapu implementacji produktu.
