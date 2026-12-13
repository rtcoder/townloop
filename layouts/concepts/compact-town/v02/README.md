# CT-02 — więcej ulic, 1200 × 1200 mm, 15 miejsc

2026-12-13. Rewizja [CT-01](../v01/README.md), którą zachowano bez zmian.
Użytkownik zlecił lekkie powiększenie mapy, więcej ulic i usunięcie pięciu
miejsc parkingowych. **1200 × 1200 mm to dobrany roboczo wymiar**, nie osobno
zatwierdzona specyfikacja wykonawcza. Nadal tylko statyczny projekt mapy.

![Mapa CT-02](compact-town.png)

[PNG](compact-town.png) · [edytowalny SVG](compact-town.svg) ·
[geometria](layout-concept.json) · [kontrola i graf kierunków](geometry-check.json).
Jednostki: mm. Początek w lewym górnym rogu płyty, X w prawo, Y w dół.
Legenda leży poza płytą; przy wydruku skalować sam kwadrat płyty.

## Zmiany

| Element | CT-01 | CT-02 |
| --- | --- | --- |
| Płyta | 1000 × 1000 mm | 1200 × 1200 mm |
| Powierzchnia | 1 m² | 1,44 m²: +44% |
| Stanowiska P1 / P2 | 10 / 10 | 8 / 7 |
| Nowe połączenia uliczne | — | 3 |
| Skrzyżowania z sygnalizacją | 1 | 2 |
| Flota | 20 aut | nadal 20 aut |
| Auto / jezdnia | 60 × 28 × 25 / 70 mm | bez zmiany |

Dodano dolną ulicę poprzeczną na wschód, północno-wschodni łącznik na południe
oraz łukowatą ulicę na północ w części południowo-wschodniej. Nadal są pętla
zgodna z ruchem wskazówek zegara, górna poprzeczna na zachód, centralny skrót
na południe i rondo z ruchem przeciwnym do wskazówek zegara.
Wszystkie ulice są jednokierunkowe. Nie ma pary ulic nakazujących jechać na siebie
bez legalnego wyjazdu; wlot łukowaty od południa skręca na wschód w dolną ulicę.

Nowa sygnalizacja steruje przecięciem centralnej ulicy z dolną poprzeczną;
zachowano światła na południowym połączeniu z pętlą. Pętla ma pierwszeństwo
poza sterowanym wlotem, na rondzie ustępują wjeżdżający, parkingi mają STOP
przed wyjazdem. Pozostałe zaznaczone włączenia podporządkowano ulicy przyjmującej.
Symbole wyrażają reguły, a nie zweryfikowane położenia fizycznych słupków.

Przykłady wariantów tras: z góry na dół przez rondo i środek albo po wschodniej
pętli; z zachodniej części do wschodniej nową poprzeczną albo pętlą przez północ;
z południowo-wschodniej części nowym łukiem albo dalej pętlą. Parkingi nie są
przeznaczone do tranzytu. Nie symulowano jeszcze korków ani czasów przejazdu.

## Parkingi i budynki

Stanowiska pozostają 76 × 44 mm, alejki 140 mm, dojazdy 80 mm z poszerzeniem,
rezerwa przed i za najdłuższym rzędem wynosi 100 mm. Moduły skrócono z 420 do
376 mm; każdy ma 292 mm szerokości. W P2 usunięte ósme stanowisko zastępuje
niewielka rezerwa zieleni. Łączny obrys modułów zajmuje 0,219584 m², około
15,25% płyty, bez zewnętrznych dojazdów. Rondo nadal Ø210 mm, wyspa Ø80 mm.

P1: 01–08. P2: 09–15, w tym 12 dla karetki i 15 dla radiowozu.
To **13 ogólnych i 2 służbowe miejsca**. Zachowano cztery domy 70 × 60 mm;
powiększono pracę do 90 × 70, sklep do 80 × 70, szpital do 100 × 75
i komisariat do 75 × 65 mm. Są to umowne bryły do dopracowania, bez ustalonej
skali architektonicznej i wysokości. Obiekty korzystają ze wspólnych parkingów.

**15 miejsc nie pomieści całej floty 20 aut.** Najnowsza prośba o redukcję
parkowania zmienia wcześniejszy wymóg pełnego postoju w tym wariancie.
Nie zmniejszono po cichu floty. Co najmniej pięć aut musi znajdować się na
drogach albo poza płytą. Pięć żółtych obrysów na ulicach ilustruje ten bilans,
nie wymóg ciągłej jazdy ani sprawdzoną klatkę symulacji. Docelową obsługę pełnego
postoju/ładowania trzeba ustalić osobno. Na parkingach nadal proponowane jest
cofanie na stanowisko, wyjazd przodem i jeden manewrujący samochód naraz.

## Weryfikacja

Sprawdzono: 15 unikalnych stanowisk, podział 8 + 7, obrysy aut na stanowiskach,
granice płyty, brak kolizji budynków z jezdniami/parkingami/dojazdami oraz
kierunkową osiągalność całej sieci i obu parkingów. Najmniejsza przerwa bryły
budynku od nawierzchni wynosi około 12,9 mm. Auto ma po 8 mm do granic miejsca,
czyli 5 mm po rozszerzeniu obrysu o robocze 3 mm.

Próbkowane promienie osi krzywych: środek minimum około 304 mm, nowa ulica
łukowata około 212 mm, wobec założenia R70 tylnej osi auta. Nie oznacza to
sprawdzenia skrętów na ich końcach. Pełne manewry parkowania, tory skrzyżowań,
wloty ronda, fazy świateł, chodniki i wyposażenie pozostają **niezweryfikowane**.
Nie przenosimy wyników pełnych manewrów z TR-02 na tę mapę. Nie powstały
aplikacja, firmware ani modele do druku.
