# CT-03 — charakter miasteczka TR-02 na 1200 × 1200 mm

2026-12-13. Użytkownik wybrał **1,2 × 1,2 m i 15 miejsc**, kręte ulice,
nieregularne skrzyżowania i kilka mniejszych parkingów zamiast dwóch dużych.
To nowa koncepcja inspirowana TR-02, nie jego pomniejszenie. Starsze mapy
zachowano. Nadal wyłącznie statyczny projekt, bez aplikacji i firmware.
Wymiar płyty i liczba miejsc pochodzą od użytkownika; geometria jest propozycją.

![Mapa CT-03](compact-town.png)

[PNG](compact-town.png) · [edytowalny SVG](compact-town.svg) ·
[geometria](layout-concept.json) · [raport kontroli](geometry-check.json) ·
[lokalne tory parkowania](parking-maneuvers.json).
Współrzędne w mm, początek w lewym górnym rogu płyty, X w prawo, Y w dół.
Kąty torów w radianach, dodatnie obroty zgodne z ruchem wskazówek zegara.
Przy wydruku skalować sam kwadrat płyty, bez legendy i marginesów SVG.

## Układ miasta

- Kręta dwukierunkowa pętla obwodowa oraz nieregularna ulica przez środek.
- Dwa ronda R1/R2, każde z trzema połączeniami; różne kąty dojścia ulic.
- Jednokierunkowy łącznik z północy do centrum oraz z centrum na południe.
- Dwa skrzyżowania z sygnalizacją: B na północy i J w centrum. Na południu E
  pierwszeństwo ma ulica obwodowa, a lokalny łącznik jest podporządkowany.
- Cztery parkingi w osobnych kwartałach, różne orientacje, osobne wjazdy
  i wyjazdy. Każdy wyjazd podporządkowano ulicy znakiem STOP.
- Dziewięć budynków: cztery domy, sklep, zakład pracy, szpital, policja i urząd.

Ronda mają ruch przeciwny do wskazówek zegara i pierwszeństwo dla pojazdów
na obwiedni. Przerywana linia oznacza jezdnię dwukierunkową, żółte strzałki
kierunek ulic lokalnych, białe kierunek parkingów i rond. Symbole świateł/znaków
opisują organizację ruchu; nie wyznaczają sprawdzonych miejsc montażu słupków.
Fazy świateł i geometria linii zatrzymania nie zostały jeszcze zaprojektowane.

Między R1 i R2 można jechać przez centrum, północną częścią pętli albo południową.
Osiedla i usługi mają różne drogi dojazdu. Sprawdzono graf kierunków wraz
z osobnymi punktami przyłączenia parkingów; nie symulowano kolejek ani czasów.
Parkingi służą do obsługi celów podróży, nie do tranzytu omijającego korki.

## Bilans i wymiary

| Parking | Otoczenie | Numery | Miejsca |
| --- | --- | --- | ---: |
| P1 | osiedle północne i sklep | 01–04 | 4 |
| P2 | zakład pracy | 05–08 | 4 |
| P3 | osiedle południowe | 09–12 | 4 |
| P4 | szpital, policja, urząd | 13–15 | 3 |
| Razem | 13 ogólnych + 2 służbowe | 14: karetka, 15: radiowóz | **15** |

Flota pozostaje roboczo **20 aut**, więc pięć nie ma stanowiska na płycie.
Mogą znajdować się na drogach albo poza makietą; nie zakładamy nieprzerwanej jazdy.
Na ilustracji pokazano część zaparkowanych samochodów, a nie całą flotę.
Pełny postój i ładowanie nadal wymagają osobnego rozwiązania.

| Element | Wymiar |
| --- | --- |
| Auto | 60 × 28 × 25 mm |
| Jezdnia dwukierunkowa / jednokierunkowa | 100 / 70 mm |
| Rondo: średnica zewnętrzna / wyspa | 210 / 80 mm |
| Stanowisko / alejka / dojazd | 76 × 44 / 140 / nominalnie 80 mm |
| Obrys modułu parkingu P1–P3 | 300 × 216 mm, bez dojazdów |
| Obrys modułu P4 | 256 × 216 mm, bez dojazdów |
| Domy M1–M4 | 75 × 55 mm |
| Sklep C1 / urząd C2 | 70 × 55 mm |
| Praca W1 / szpital H1 / policja K1 | 90 × 65 / 90 × 70 / 75 × 60 mm |

Budynki są umownymi bryłami, nie modelami w jednolitej skali architektonicznej.
Wysokości, dachy, chodniki i dojścia piesze pozostają do opracowania.

Moduł parkingu bazuje na lokalnym manewrze z TR-02: jeden rząd stanowisk,
alejka 140 mm, **100 mm rezerwy za ostatnim miejscem**. Przed początkiem rzędu
alejka wystaje o 24 mm i łączy się z osobnym dojazdem. W odróżnieniu od CT-02
nie ma dwóch rezerw po 100 mm. Zmianę sprawdzono na lokalnych torach parkowania;
nie potwierdza ona jeszcze wjazdu z ulicy ani miejsca oczekiwania przed wyjazdem.
Same nawierzchnie czterech modułów zajmują 0,212 m²; dojazdy są dodatkowe.

## Co sprawdzono

1. Obrysy nawierzchni i zabudowy mieszczą się na płycie. Budynki nie kolidują
   z jezdniami, parkingami i dojazdami; najmniejsza przerwa wynosi około 15,1 mm.
2. Jest 15 oddzielnych stanowisk. Obrysy wszystkich 15 zaparkowanych aut
   mieszczą się z marginesem 3 mm w swoich miejscach.
3. Dla każdej zatoki sprawdzono cofanie z alejki po łuku R70 tylnej osi
   i cofanie proste na miejsce, a także wyjazd przodem tym samym torem:
   **15 wjazdów + 15 wyjazdów wewnątrz parkingów**. Powiększony o 3 mm obrys
   pozostaje na nawierzchni modułu i nie dotyka innych zaparkowanych aut
   ani budynków. Najmniejsza odległość od innego auta: około 10,91 mm.
4. Sprawdzono graf dróg i kierunki połączeń parkingów. Z każdego parkingu
   można osiągnąć pozostałe i wrócić. To kontrola topologii, nie torów kół.

Manewry korzystają z założonej odległości przodu od tylnej osi 42,5 mm,
tylnego zwisu 17,5 mm oraz R70; wartości nie są pomiarem fizycznego prototypu.
Jeden samochód manewruje na całym parkingu wraz z jego dojazdami naraz.

**Niezweryfikowane:** pełne tory dojazdów, wybór właściwego pasa przy włączeniu,
skręty na ulicach i rondach, obwiednie dwóch mijających się aut na łukach,
miejsce na kolejki i pełne zatrzymanie przed ulicą, fazy sygnalizacji,
przejścia, słupki oraz dokładność prowadzenia. Nie deklarujemy gotowości do budowy.
Następny krok po ocenie układu: sprawdzenie tych połączeń i ewentualne poszerzenia.
