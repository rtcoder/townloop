# Kamera nad makietą — wariant do ponownego rozważenia

2026-12-12. Użytkownik poprosił o opis pierwotnie odrzuconej opcji. To zgoda
na analizę, nie wybór kamer zamiast UWB ani zgoda na zmianę mapy/implementację.
Płyta TR-02: 2800 × 2100 mm, auta 60 × 28 × 25 mm, do 30 pojazdów.

## Zasada i podział zadań

Nad makietą sztywno zamontowana kamera lub kilka kamer. Na dachu każdego auta
płaski, matowy, unikalny znacznik AprilTag albo ArUco. Jedna rozpoznana tabliczka
dostarcza ID i uporządkowanych narożników, z których po kalibracji wyznaczamy
pozycję i orientację. Dwa znaczniki F/R nie są konieczne do rozróżnienia kierunku;
większa baza lub dodatkowy znacznik może później poprawić odporność/precyzję.
To znaczniki przeznaczone do lokalizacji, nie zwykłe kody QR [1,2].

```text
kamery → detekcja ID/narożników → pozycja i kierunek na planszy
       → centralny sterownik ruchu → radio → napęd i skręt auta
```

Auto zachowuje moduł radiowy do komend, napęd, skręt i watchdog. Nie potrzebuje
UWB do lokalizacji. Rejestr przypisuje numer nadrukowanego znacznika do UID
sterownika radiowego. Bez pewnego przypisania nie wolno sterować pojazdem.
Każda obserwacja zawiera czas ekspozycji, jakość i niepewność pozycji/kąta.
Kamera nie wysyła sama poleceń — robi to kontroler makiety.

Po ręcznym przestawieniu odczytujemy ten sam kod w nowym miejscu bez stanowiska
rejestracji, jeśli znacznik jest widoczny. Pasywny nadruk jest widoczny również
przy wyłączonym aucie; nie oznacza to możliwości sterowania nim bez zasilania.
Wiele aut można wykrywać w jednej klatce. Wydajność dla 30 aut i docelowych
strumieni wideo wymaga pomiaru na wybranym komputerze.

## Znacznik i optyka

Punkt startowy do próby: kod o boku około 20 mm, z dodatkowym białym marginesem
na płaskiej tabliczce. Wielkość tabliczki i miejsce na dachu są do sprawdzenia;
28 mm szerokości całego auta nie gwarantuje tyle płaskiego dachu. Rodzina kodów
musi mieć zapas ponad 30 aut i osobne znaczniki referencyjne. Czarno-biały wzór
pozostaje widoczny na modelu. Dekorowanie/zasłanianie wzoru wymaga ponownego testu.

Rozdzielczość na powierzchni, obliczona dla idealnego widoku prostopadłego,
kwadratowych pikseli, bez obcięcia płyty i bez zapasu kadru:

| Konfiguracja | Obejmowany prostokąt | Skala [mm/piksel] | Kod 20 mm [piksele/bok] |
| --- | --- | ---: | ---: |
| Jedna kamera 1920 × 1080 | cała plansza 2800 × 2100 | 1,94 | 10,3 |
| Jedna kamera 3840 × 2160 | cała plansza 2800 × 2100 | 0,97 | 20,6 |
| Każda z czterech kamer 3840 × 2160 | obszar 1600 × 1200 | 0,56 | 36,0 |

Proporcje płyty 4:3 i obrazu 16:9 oznaczają, że ogranicza nas wysokość kadru:
2100/2160, nie samo 2800/3840. Cztery obszary 1600 × 1200 w układzie 2 × 2
mogą obejmować płytę z zakładkami 400 mm w X i 300 mm w Y. To propozycja geometrii,
nie gwarancja widoczności za budynkami, liczba dobranych kamer ani mapa montażu.
Zapas kadru i zniekształcenia obniżają efektywną rozdzielczość. Nie deklarujemy
minimalnej liczby pikseli wymaganej przez dowolną rodzinę kodu.

Skala piksela nie jest dokładnością pomiaru: wpływają na nią narożniki, ostrość,
kalibracja, światło, geometria montażu, kąt widzenia i ruch. Cel 1–3 mm ma
bardziej bezpośrednią drogę weryfikacji optycznej niż w dotychczas rozważonym
UWB, ale nie jest zatwierdzonym wynikiem. Szczególnie trzeba sprawdzić kąt małego
znacznika i wynikający z niego błąd całego obrysu pojazdu.

## Kalibracja i wysokość dachu

Potrzebne parametry obiektywu/dystorsji, położenie każdej kamery względem planszy,
wzorce o znanych współrzędnych oraz transformacja znacznik → podwozie/tylna oś.
Znaczniki kontrolne na planszy pozwolą wykrywać przesunięcie kamery. Autofokus,
zoom i stabilizacja cyfrowa zmieniają geometrię; na czas pracy ustawić stały tor
optyczny. Statyw/stelaż nie może drgać razem z makietą.

Nie wolno bez poprawki rzutować dachu na homografię jezdni. Przykład kamery
pionowej H=2000 mm, dachu h=25 mm i odległości poziomej od osi r=1400 mm:
błąd takiego rzutu wynosi r*h/(H-h) ≈17,7 mm. Trzeba uwzględnić znaną wysokość
znacznika i geometrię kamery lub estymować pozę; różne wysokości aut wymagają
odpowiednich danych. Płaski znacznik nie gwarantuje sam idealnej estymacji 3D.

## Kamery, światło, komputer

- Sztywny stelaż nad makietą, kamery z dopasowanymi obiektywami i polami widzenia.
  Wysokość wynika z obiektywu i obszaru; nie zakładać, że dowolna kamerka obejmie
  całą makietę z niskiego montażu. Do próby jedna kamera i fragment docelowej sceny.
- Równomierne rozproszone oświetlenie, matowe nadruki, krótka stała ekspozycja.
  Nocny tryb miasta nie może po prostu zgasić światła potrzebnego pomiarowi;
  IR jest możliwym osobnym projektem wymagającym zgodnej kamery, oświetlenia i druku.
- Global shutter ogranicza zniekształcenia ruchu wynikające z odczytu kolejnych
  wierszy. Rolling shutter nie jest automatycznie wykluczony przy wolnych autach,
  ale jego błędy trzeba zmierzyć. Global shutter nie usuwa rozmycia przy zbyt
  długiej ekspozycji [3].
- Przewodowe wideo z kontrolowanym buforowaniem i znacznikami czasu. Przy wielu
  kamerach zsynchronizować ekspozycję albo poprawnie uwzględniać różne czasy;
  nie uśredniać bezpośrednio pozycji z różnych chwil.
- PC/mini-PC jako kandydat do pierwszej próby; posiadane Raspberry Pi ma nieznany
  model. Nie zakładać obsługi czterech strumieni 4K z detekcją 30 aut na nim.
  Przepustowość USB/Ethernet/CSI i dekodowanie obrazu wymagają doboru.

Przykład dostępnego typu sprzętu, nie wybór dla całej planszy: Raspberry Pi
Global Shutter Camera ma tryb 1456 × 1088 do 60 Hz [4]. To nie kamera 4K;
parametrów tabeli 4K nie można przypisać temu modułowi.

## Ograniczenia i zachowanie w ruchu

Budynki, lampy, drzewa, dłoń i zadaszone parkingi zasłaniają dach. Zakładki kamer
pomagają, ale nie zapewniają widoczności pod pełnym dachem garażu. Obszary zasłonięte
muszą być wykluczone lub mieć inny pomiar. Nie zgadujemy ID z ciągłości śladu,
gdy kod jest nieczytelny; zachowujemy stan niepewny i odpowiednio blokujemy ruch.

30/60 klatek/s to propozycja docelowego odświeżania, nie wynik. Liczy się cały
czas od ekspozycji przez detekcję i radio do wykonania komendy. Przy 40 mm/s
50 ms opóźnienia oznacza 2 mm ruchu. Wiek pomiaru, kąt, poślizg i droga zatrzymania
muszą mieścić się w budżecie prowadzenia, a nie tylko sam błąd środka znacznika.

## Rekomendacja i próba

Ocena asystenta: jeśli użytkownik dopuści widoczny stelaż i kody na dachach,
optyka nad makietą jest obecnie najbardziej obiecującym kierunkiem do sprawdzenia
centralnego prowadzenia naszych małych aut. Zmniejsza elektronikę w autach
oraz instalację w nawierzchni; przenosi trudność na optykę, obliczenia i widoczność.
Nie wymaga zmiany zasady, że auto wykonuje polecenia centrali.

Najpierw jedna kamera, kilka kodów 20–24 mm na docelowej wysokości dachu i
fragment sceny z budynkiem. Sprawdzić środek/brzegi kadru, różne obroty,
światło, jazdę, gęste parkowanie i ręczne przestawienie. Porównać pozycję i kąt
z niezależnym wzorcem; raportować P95/P99, maksimum, utraty ID i latencję.
Potem pełne pokrycie planszy, granice kamer i 30 aut. Dopiero wyniki określą
liczbę kamer, wielkość znacznika oraz dopuszczalną prędkość. Bez kodu i zakupów.

## Źródła pierwotne, sprawdzone 2026-12-12

1. [University of Michigan — AprilTag](https://april.eecs.umich.edu/software/apriltag).
2. [OpenCV — Detection of ArUco Markers](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html).
3. [Basler — Electronic Shutter Types](https://docs.baslerweb.com/electronic-shutter-types).
4. [Raspberry Pi — Camera Module hardware](https://www.raspberrypi.com/documentation/accessories/camera.html).
