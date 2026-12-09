# Stan projektu

Aktualizacja: 2026-12-09.

Projekt jest na etapie projektowania. Przygotowano infrastrukturę repozytorium:
instrukcje agentów, trwałą dokumentację, workflow Pages, CI i pakowanie wydań.
Testy lokalne obejmują sumy kontrolne, odtwarzalność paczki, pomijanie lokalnych
zmian i kontrolę kompletności. Workflow release wymaga pierwszego rzeczywistego
tagu do potwierdzenia publikacji na GitHub; nie utworzono testowego wydania.

Aktualny plan to [wariant 04 — wymiary i manewry](../layouts/concepts/v04/README.md).
Rzut techniczny 1000 × 1000 mm ma 34 miejsca: 12 przy domach, 12 przy pracy,
6 szpitalnych i 4 policyjne; razem 30 ogólnych + 4 służbowe. Propozycja robocza:
auto 45 × 22 mm, rozstaw osi 27 mm, minimalny promień tylnej osi R55,
jezdnie 90 mm, stanowiska 60 × 36 mm, alejki 100 mm. Zewnętrzne lewoskręty R100.
Dwa wspólne parkingi osiedlowe zastąpiły sześć indywidualnych podjazdów;
wszystkie parkingi mają wjazd północny i wyjazd południowy.
Sprawdzono 34 stanowiska i 135 przebiegów z obrysem powiększonym o 3 mm;
wszystkie mieszczą się przy zadanych warunkach. Nie sprawdzono dynamiki ruchu
ani rzeczywistego sprzętu. Auto musi cofać; w jednej alejce manewruje jedno auto.
To propozycja do oceny użytkownika, nie zatwierdzona specyfikacja produkcyjna.

Nie istnieją jeszcze aplikacja sterująca, symulator, firmware, wykonywalna mapa,
modele do druku ani schematy. Nie wybrano stosu aplikacji i mechaniki pojazdów.
Strona Pages jest informacją o projekcie, nie symulatorem.

Przegląd sprzętu: [wykonalność samochodu i porównanie napędów](research/2026-12-09-vehicle-feasibility.md).
Nie zatwierdzać jeszcze 45 × 22 mm: małe części istnieją, ale nie dobrano kompletnej
mechaniki i ogniwa o odpowiednim prądzie. Sprawdzony LiPo 70 mAh / 70 mA odpada
przy badanym silniku i serwie (wstępny szczyt około 560 mA). Rekomendacja asystenta:
własny napęd i aktywny skręt w każdym aucie. Wspólny łańcuch pod makietą nie zapewnia
niezależnego ruchu; osobne wózki wymagają bardziej złożonej infrastruktury.
Obrys 60 × 28 × 25 mm jest tylko alternatywą do próby, nie nowym wymiarem mapy.

Następny krok: uzgodnić architekturę ruchu i przygotować montażowy rzut/przekrój
jednego podwozia z konkretnymi częściami, następnie potwierdzić je próbą fizyczną.
Program powstanie po ustaleniu mapy. Docelowy układ cyfrowy i fizyczny ma być wspólny.

Utworzono cztery skille projektowe w `.agents/skills/`: symulacja, elektronika,
modele do druku i wydania. Zakres i odnośniki są w [SKILLS.md](SKILLS.md)
oraz `AGENTS.md`. Ich istnienie nie zmienia etapu implementacji produktu.
