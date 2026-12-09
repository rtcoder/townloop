# Wariant 04 — geometria makiety 1000 × 1000 mm

Data: 2026-12-09. Status: propozycja wymiarów i rozmieszczenia do oceny użytkownika.
To statyczny projekt mapy, nie implementacja aplikacji ani dokumentacja produkcyjna.

**Wniosek: układ mieści się geometrycznie dla auta 45 × 22 mm, które potrafi
cofać i osiąga promień toru środka tylnej osi 55 mm.** Na makiecie jest 34 miejsc,
więc cała flota 20–30 pojazdów może stać jednocześnie. Przy zajętych pozostałych
33 stanowiskach każde sprawdzone auto może opuścić swoje miejsce bez przestawiania
sąsiadów. W jednej alejce manewruje jedno auto; nie jest to dowód braku korków
lub zakleszczeń przy dowolnym jednoczesnym ruchu.

## Pliki i skala

- [Mapa z wymiarami — PNG](townloop-plan-v04-dimensions.png).
- [Mapa z wymiarami — edytowalny SVG](townloop-plan-v04-dimensions.svg).
- [Obwiednie manewrów — PNG](townloop-v04-maneuvers.png).
- [Obwiednie manewrów — SVG](townloop-v04-maneuvers.svg).
- [Wyniki 135 kontroli geometrycznych — JSON](geometry-check.json).

PNG jest podglądem. Główny SVG ma arkusz **1460 × 1180 mm**, obejmujący
makietę **1000 × 1000 mm**, marginesy wymiarowania i legendę. Przy wydruku 100%
bez dopasowania do strony bok makiety ma 1000 mm. Przed użyciem sprawdzić
odcinek kontrolny 100 mm; zwykła kartka A4 wymaga pomniejszenia albo kafelkowania.
Arkusz manewrów ma osobne powiększenia i nie jest szablonem w skali 1:1.
Nie ustalono skali modelarskiej względem prawdziwego miasta.

## Roboczy pojazd

| Parametr | Wartość | Znaczenie |
| --- | ---: | --- |
| Długość × maksymalna szerokość | 45 × 22 mm | Cały obrys, wraz z wystającymi elementami |
| Rozstaw osi | 27 mm | Model kinematyczny pojazdu z osią skrętną |
| Zwis przedni / tylny | 9 / 9 mm | Tylna oś jest 9 mm od końca auta |
| Minimalny promień toru środka tylnej osi | 55 mm | Nie promień krawężnika ani zewnętrznego narożnika auta |
| Równoważny kąt skrętu | około 26,15° | atan(27/55); nie kąty obu kół mechanizmu Ackermanna |
| Dodany margines obrysu | 3 mm na każdą stronę | Roboczy budżet błędu prowadzenia i wykonania |
| Wysokość / prześwit | Nieustalone | Bez znaczenia dla tego płaskiego sprawdzenia; brak mostów |

Punkt odniesienia to środek tylnej osi. W lokalnym układzie rzeczywisty obrys
obejmuje x = −9…36, y = −11…11 mm; obrys z marginesem: x = −12…39,
y = −14…14 mm. Przy R55 zewnętrzny promień tego powiększonego obrysu wynosi
sqrt((55 + 14)² + 39²) = **79,26 mm**, a wewnętrzny 41 mm.

Zależność R = L / tan(δ) i odniesienie do tylnej osi odpowiadają
[modelowi kinematycznemu bicycle — MathWorks](https://www.mathworks.com/help/robotics/ref/bicyclekinematics.html).
Wymiary są propozycją projektową, nie pomiarami istniejącego samochodzika.
Nie potwierdzono jeszcze, że napęd, zasilanie i sterowanie zmieszczą się w tym obrysie.

## Drogi, parkingi i zabudowa

| Element | Wymiar |
| --- | --- |
| Jezdnia dwukierunkowa | 90 mm = 2 pasy po 45 mm |
| Stanowisko | 60 mm wzdłuż auta × 36 mm wszerz |
| Alejka parkingowa | 100 mm, ruch z północy na południe |
| Moduł parkingowy | 60 + 100 + 60 = 220 mm |
| Wjazd / wyjazd | Gardło 100 mm, lokalne poszerzenie przy ulicy do 150 mm |
| Pętla: krawędź wewnętrzna / oś / zewnętrzna | R65 / R110 / R155 mm |
| Pętla: tory tylnej osi na dwóch pasach | R87,5 i R132,5 mm |
| Centralne skręty i prawe włączenia | R55 mm toru tylnej osi |
| Lewe skręty na zewnętrznych skrzyżowaniach T | R100 mm toru tylnej osi |
| Zaokrąglenia wklęsłych narożników jezdni | R25 mm |
| Rezerwa między jezdnią a brzegiem płyty | Min. 35 mm |
| Pas pieszy / wolny pas przy ulicach | 10 mm, przerwany na zjazdach |
| Dom | 70 × 55 mm |
| Warsztat / szpital | 70 × 70 mm |
| Sklep / policja | 70 × 65 mm |

Stanowisko zostawia łącznie 15 mm wzdłuż i 14 mm wszerz względem nominalnego
auta. Samo miejsce nie wystarcza do oceny skrętu — osobno sprawdzono obwiednie
w alejce. R55 jako lewoskręt przy zewnętrznym skrzyżowaniu naruszał roboczy margines
przy krawędzi drogi; dlatego projekt przewiduje tam łagodniejszy R100.

## Pojemność i zmiany względem wariantu 03

| Parking | Stanowiska | Liczba | Przeznaczenie |
| --- | --- | ---: | --- |
| PZ | 01–06 | 6 | D1: 01–02, D2: 03–04, D3: 05–06 |
| PW | 07–12 | 6 | D4: 07–08, D5: 09–10, D6: 11–12 |
| PR | 13–24 | 12 | Warsztat i sklep |
| PS | 25–30 | 6 | Szpital, w tym 29–30 służbowe |
| PS | 31–34 | 4 | Policja, w tym 33–34 służbowe |
| **Razem** | **01–34** | **34** | **30 ogólnych + 4 służbowe** |

Zachowano pętlę obwodową, krzyż ulic i cztery kwartały. Sześć osobnych podjazdów
zastąpiono dwoma wspólnymi parkingami osiedlowymi po 6 miejsc; domy ustawiono
w dwóch kolumnach. Przydział po dwa miejsca na dom pozostaje. Wszystkie cztery
parkingi mają wjazd od północy i wyjazd na południe — dotyczy to również PS,
który w poprzedniej koncepcji miał włączenie od wschodu. Przy warsztacie zostaje
wolny dojazd do wschodniej ściany budynku. Rozmieszczenie służy wykonalnym manewrom,
a nie zachowaniu proporcji wcześniejszej ilustracji bez skali.

Czerwone punkty przy centralnym skrzyżowaniu oznaczają proponowane sygnalizatory.
Przejście jest płaskim oznakowaniem. Ten arkusz nie ustala ostatecznych słupków,
znaków STOP, linii zatrzymania ani instalacji; ich bryły muszą zmieścić się poza
obwiedniami ruchu. Powierzchnia parkingów ma pozostać wolna od dodatkowych przeszkód.

## Współrzędne do kolejnej rewizji

Jednostka mm; (0,0) w lewym górnym rogu płyty, x w prawo, y w dół.
Zakresy opisują krawędzie, nie środki elementów. Wszystkie stanowiska mają 60 × 36.

- Oś pętli: zaokrąglony prostokąt x/y = 80…920, promień 110; środki łuków
  (190,190), (810,190), (810,810), (190,810).
- Jezdnia pętli: zewnętrzny zaokrąglony prostokąt 35…965, R155, minus
  wewnętrzny 125…875, R65. Łączniki: x = 455…545 oraz y = 455…545.
  Wklęsłe krawężniki skrzyżowań zaokrąglone R25.
- PZ: moduł x = 225…445, y = 125…455; zachodni rząd x = 225…285,
  wschodni 385…445; początki rzędów y = 205, 277, 349. Numery parami W/E.
- PW: moduł x = 645…865, y = 125…455; rzędy x = 645…705 i 805…865;
  te same y co PZ. Numery parami W/E.
- PR: moduł x = 225…445, y = 545…875; rzędy jak PZ;
  początki stanowisk y = 615, 651, 687, 723, 759, 795.
  Zachodni rząd 13–18, wschodni 19–24.
- PS: moduł x = 645…865, y = 545…875; rzędy jak PW;
  początki stanowisk y = 620, 656, 692, 728, 764.
  Zachodni rząd 25–29, wschodni 30–34.
- Powierzchnie modułów przycięte o 10 mm od ulic; gardła zjazdów na osiach
  x = 335 i 755, szerokość 100, po 25 mm rezerwy na poszerzenie po bokach.
- Domy D1–D3: x = 145…215; D4–D6: x = 565…635;
  początki y = 195, 267, 339; każdy 70 × 55.
- Warsztat: (145,565), 70 × 70; sklep: (145,755), 70 × 65.
  Szpital: (565,565), 70 × 70; policja: (565,755), 70 × 65.
- Plac przed garażem warsztatu: x = 215…285, y = 555…602, połączony z PR.
  Budynki są przeszkodami wyłączonymi z powierzchni jazdy.

SVG zachowuje geometrię rysunku. To jeszcze nie format mapy dla przyszłego programu.

## Co sprawdzono

Wykonano lokalne obliczenia obwiedni prostokątnego auta z marginesem 3 mm:
34 kontrole postojowe oraz **135 kontroli przejazdów, wszystkie dodatnie**.
Zapis wyników: `geometry-check.json`.

| Kontrola | Liczba |
| --- | ---: |
| Wycofanie ze stanowiska, równoważne odwróconemu wjazdowi przodem | 34 |
| Dojazd od ulicy do pozycji rozpoczęcia parkowania | 34 |
| Odjazd po wycofaniu do ulicy | 34 |
| Narożniki pętli: obydwa kierunki × 4 | 8 |
| Centralne skrzyżowanie: prawo/lewo × 4 | 8 |
| Zewnętrzne skrzyżowania T: cztery skręty × 4 | 16 |
| Dojazd przed garaż warsztatu | 1 |
| **Razem** | **135** |

Obliczenia traktują pozostałe auta jako zaparkowane obrysy 45 × 22 bez błędu
pozycji; margines 3 mm dodano do auta poruszającego się. Minimalna odległość od
tej powiększonej obwiedni do zaparkowanego sąsiada wyniosła **3,43 mm**.
Po dodaniu marginesu po 3 mm do obu mijających się aut na łuku pętli pozostaje
**9,64 mm** między obwiedniami. Pełne wyniki odległości do krawędzi są w raporcie.

Położenia próbkowano co najwyżej około 2 mm na prostych i 0,5° na łukach;
pomiędzy kolejnymi obrysami użyto otoczek wypukłych i dodatkowego bufora 0,02 mm.
To numeryczna kontrola statycznej geometrii, nie symulacja dynamiki i nie pomiar sprzętu.

Manewr ze stanowiska zachodniego: cofnięcie tylnej osi o 30 mm w alejkę, następnie
cofnięcie po ćwiartce koła R55 w stronę północy aż auto jest skierowane na południe.
Dla stanowiska wschodniego analogicznie, lustrzane odbicie względem osi alejki.
Potem jazda przodem na południe. Wjazd na miejsce jest odwróceniem tego manewru.
Dojazd od północnej ulicy i wyjazd na południową ulicę wykorzystują prawe skręty.
Na ciasnych przejściach prosta–łuk dopuszczamy zatrzymanie i zmianę ustawienia kół.

## Warunki, które trzeba potwierdzić przed budową

- Prototyp musi zmieścić cały ruchomy obrys w 45 × 22 mm, cofać i osiągać R55.
  Wymiana na auto 60 mm długości wymaga ponownego projektu: miejsce 60 mm nie
  pomieści go z przyjętym marginesem po 3 mm.
- Nie zatwierdzono jeszcze wysokości, prześwitu, promienia rzeczywistych kół,
  mocowań, materiałów, skali modelarskiej ani upakowania elektroniki.
- Tory zakładają skręt ustawialny przy zatrzymanym aucie. System prowadnic
  wymagający ciągłego ruchu lub nieobsługujący cofania wymaga nowej kontroli.
- Na skrzyżowaniach tory kolizyjne trzeba rozdzielić w czasie; na parkingach
  zapewnić rezerwację alejki. Wjazd oczekującego auta nie może blokować wyjazdu.
- 3 mm to założenie, nie zmierzona dokładność prowadzenia. Po pomiarze prototypu
  trzeba powtórzyć analizę z jego obrysem, rzeczywistym promieniem i błędem pozycji.
- Brak implementacji, firmware, CAD do druku i doboru podzespołów w tej rewizji.
