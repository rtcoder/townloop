# Lokalizacja do 1000 zł i robocze prędkości

Data: 2026-12-13. Analiza i obliczenia, bez implementacji i prób fizycznych.

## Ustalenia użytkownika

- Czujniki lokalizacji mogą znajdować się na autach; znosi to wcześniejszy
  wymóg pomiaru wyłącznie przez czujniki w planszy. Centralne decyzje o ruchu zostają.
- Po zleceniu rozwinięcia Lighthouse użytkownik odrzucił go ze względu na koszt.
- Budżet lokalizacji całych 30 aut: **1000 PLN** na czujniki i wspólne
  stacje/odbiorniki, bez napędu, akumulatorów i makiety.
- Użytkownik poprosił również o obliczenie prędkości. Poniższe wartości są
  propozycją asystenta do testu, nie zatwierdzonymi limitami.

## Prędkości — propozycja

| Sytuacja | Prędkość | Czas przejazdu 1 m | Obroty koła Ø8,5 mm |
| --- | ---: | ---: | ---: |
| Parkowanie i cofanie | 10–15 mm/s | 100–66,7 s | 22,5–33,7 obr./min |
| Ciasny łuk, rondo, dojazd do STOP | 20–30 mm/s | 50–33,3 s | 44,9–67,4 obr./min |
| Zwykła ulica — punkt startowy | 40 mm/s | 25 s | 89,9 obr./min |
| Prosta — dopiero po weryfikacji | 60 mm/s | 16,7 s | 134,8 obr./min |

Wzory: czas = droga / prędkość; obroty = 60v/(πD), przy v i D w mm.
Na początek prób lokalizacji przyjąć 20 mm/s, zwiększać po pomiarze błędów.
40 mm/s daje około 70 s na odcinku długości 2,8 m (nie uwzględnia świateł/skrętów).

W [mechanice v02](vehicle-60-v02/README.md) już założono regulację 20–40 mm/s.
Szacunek 119 mm/s bez obciążenia dla G90M przy 3 V pochodzi ze starej karty
silnika i liniowej ekstrapolacji; nie jest zmierzoną prędkością samochodu.
Płynne 10–15 mm/s wymaga sprawdzenia ruszania, tarcia i regulacji; nie wynika
automatycznie z możliwości zmniejszenia PWM.

### Opóźnienie i hamowanie

Nie znamy jeszcze opóźnienia wybranej lokalizacji. Dla przykładowego łącznego
wieku pomiaru i opóźnienia działania τ = 50 ms odległość bez aktualnej korekty
wynosi vτ: 1 mm przy 20 mm/s, 2 mm przy 40 mm/s, 3 mm przy 60 mm/s.
To przebyta droga, nie nieuchronny błąd estymatora z predykcją. Dochodzą błędy
pomiaru, orientacji, mechaniki i regulacji. Sama mniejsza prędkość nie usuwa
centymetrowego stałego błędu lokalizatora.

Jeśli na tę składową przeznaczymy 1 mm, v ≤ 1 mm / τ: przy 20/50/100 ms
otrzymujemy odpowiednio 50/20/10 mm/s. 50 Hz odczytu nie oznacza 20 ms całego
opóźnienia sterowania; trzeba doliczyć transmisję, obliczenia i wykonanie.

Droga zatrzymania w prostym modelu: s = vτ + v²/(2a). Dla roboczego,
NIEZMIERZONEGO a = 100 mm/s² i τ = 50 ms:
20 mm/s → 3 mm; 40 mm/s → 10 mm; 60 mm/s → 21 mm.
Do odstępów należy doliczyć niepewność pozycji i zapas. To nie test hamulców.

Dla łuku tylnej osi R70 skręt o 90° ma długość około 110 mm. Przy 20–30 mm/s
trwa 5,50–3,67 s. Przyspieszenie poprzeczne w tym punkcie wynosi v²/R,
czyli 5,7–12,9 mm/s². Nie wyznacza to granicy przyczepności; prędkości
ograniczamy przede wszystkim ze względu na sterowanie i niezweryfikowaną mechanikę.

### Prędkość w skali

Nie ustalono jednej skali geograficznej miasta. Gdyby 60 mm modelu odpowiadało
autu długości 4,5 m, byłaby to umowna skala 1:75. Przy czasie 1:1:
40 mm/s odpowiada 10,8 km/h, 60 mm/s — 16,2 km/h; 30 km/h wymaga 111 mm/s,
a 50 km/h — 185 mm/s. Nie przyjmować tych dwóch ostatnich jako celu napędu.
Symulowany czas i umowna długość tras mogą być oddzielone od fizycznej prędkości.

## Budżet i alternatywa optyczna — niezatwierdzona

1000/30 = 33,33 zł na auto jeszcze przed kosztem wspólnej infrastruktury.
Dotychczasowe źródła nie potwierdzają zestawu bez kamer spełniającego w tej
kwocie 30 ID, automatyczne rozpoznanie po przestawieniu i 1–3 mm na całej płycie.
Nie jest to dowód niemożliwości, ale nie ma podstaw do gotowej listy zakupów.

Tania kamera i nadrukowane ID są kandydatem do ponownego rozważenia, jeśli
użytkownik dopuści kamery. Ceny brutto odczytane 2026-12-13:

- Raspberry Pi Camera Module 3 Standard SC0872: **120,28 zł** w
  [Kamami](https://kamami.pl/kamery/1183085-raspberry-pi-camera-module-3-5056561803241.html).
  [Producent](https://www.raspberrypi.com/products/camera-module-3/) potwierdza
  sensor 12 MP i autofocus. Model posiadanego Pi, tryb odczytu, wydajność,
  mocowanie i przewody pozostają do sprawdzenia. Rozdzielczość fotografii
  nie oznacza tej samej rozdzielczości przy wysokiej częstotliwości wideo.
- Waveshare OV9281 USB Camera (A): **130,86 zł** w
  [Kamami](https://kamami.pl/kamery/1199752-ov9281-1mp-mono-usb-camera-a-supports-120fps-high-frame-rate-recording-global-shutter-for-cleare-5902186331143.html).
  Cztery sztuki kosztują 523,44 zł, ale mała rozdzielczość i szeroka optyka
  wymagają oceny wielkości znaczników w pikselach; nie zatwierdzono tego zestawu.

Propozycja pierwszego testu: jedna kamera na posiadanym komputerze/Pi,
sztywny uchwyt, stałe oświetlenie i 30 nadruków. Rezerwa budżetowa na uchwyt,
światło i połączenia: 200–400 zł, wyłącznie szacunek planistyczny, bez wyceny.
Nie kupować pełnego zestawu przed sprawdzeniem 1–3 mm na krawędziach i za budynkami.
Brak nowej zgody na kamery i brak wyboru konkretnego modelu.

## Zachowane wyniki przerwanej analizy Lighthouse

Propozycja była następująca: cztery stacje V2 przy narożnikach, roboczo
200 mm poza obiema krawędziami, na regulowanym stelażu 1–1,5 m nad planszą;
punkt startowy 1,2 m, skierowanie na środek pod kątem około 30° w dół.
Dwie stacje wystarczą do porównawczej próby na pustej płycie. Domyślna obsługa
Bitcraze obejmuje cztery stacje; więcej wymaga konfiguracji firmware.
[Dokumentacja](https://www.bitcraze.io/documentation/system/positioning/ligthouse-positioning-system/).
To koncepcja odłożona ze względu na koszt; wysokości budynków nie ustalono,
więc nie potwierdzono widoczności ani pokrycia.

W badaniu miniaturowych robotów uzyskano 7,25 mm RMS pozycji 2D i 11,2 mm RMS
3D, już z procedurami kalibracji — nie dowodzi to 1–3 mm dla Townloop.
[Raport zespołu Inria, sekcja 8.4.3](https://rex-radar.inria.fr/report/2024/aio/index.html).
Weryfikacja geometrii Bitcraze mierzy zgodność promieni między stacjami;
nawet niski residual wymaga porównania pozycji z niezależnym wzorcem.
[Opis kalibracji](https://www.bitcraze.io/documentation/repository/crazyflie-lib-python/master/functional-areas/lighthouse/).

Bez programowania, zmian mapy, zakupów i pomiarów sprzętowych.

## Ocena rozmowy ze zrzutu — kamera, znaczniki i HDMI

Użytkownik poprosił o opinię o załączonej rozmowie. Wypowiedzi jej uczestników
nie są nowymi wymaganiami projektu ani zgodą na zakup lub implementację.

- Kod na dachu jest właściwym kierunkiem do próby: AprilTag daje ID oraz dane
  do wyznaczania pozycji i orientacji. Nie potrzeba trenowania modelu AI ani
  czterech elektronicznych czujników na auto. Potrzebne są widoczne narożniki
  znacznika i kalibracja; układ tag–nadwozie musi być znany.
  [AprilTag, dokumentacja projektu](https://github.com/AprilRobotics/apriltag).
- Ogólna ocena „kamery do Raspberry Pi są słabe” jest nieuzasadniona. Liczy się
  konkretny sensor, obiektyw i tryb odczytu. Oficjalne modele obejmują 12 MP
  Camera Module 3 oraz kamerę global shutter. Camera Module 3 ma m.in. tryb
  2304 × 1296 przy 56 fps; to nie 12 MP przy tej samej częstotliwości.
  [Porównanie producenta](https://www.raspberrypi.com/documentation/accessories/camera.html).
- HDMI + grabber może mieć sens przy już posiadanej kamerze z odpowiednim
  wyjściem. Nie daje automatycznie lepszego pomiaru niż CSI/USB. Trzeba sprawdzić
  rzeczywisty format przechwytywania, kompresję, kolejki i opóźnienie całego toru.
  Przykładowy [adapter Waveshare](https://www.waveshare.com/wiki/HDMI_to_USB_Adapter)
  przyjmuje 4K, ale oddaje maksymalnie 1080p. Nie wszystkie grabbery mają ten limit.
- Jedna kamera 4K UHD nad całą płytą 2800 × 2100 mm, bez przechyłu i marginesu:
  pionowy wymiar planszy zajmuje 2160 pikseli, więc skala wynosi 0,972 mm/piksel.
  Idealny znacznik szerokości 24 mm ma około 24,7 pikseli; w Full HD około 12,3.
  To rachunek geometrii obrazu, nie dokładność lokalizacji ani gwarancja detekcji.
  Margines kadru, białe obrzeże wydruku i perspektywa pogarszają wykorzystanie pikseli.
  4K jest sensownym kandydatem do próby pełnej planszy; nie potwierdza jeszcze 1–3 mm.
- Kamera z boku jest możliwa, ale zwiększa zasłanianie przez budynki, skrót
  perspektywiczny i wrażliwość na wysokość dachu. Rekomendacja asystenta: wysoko,
  możliwie blisko widoku z góry; uwzględnić płaszczyznę tagów, nie tylko jezdni.
- Przy 40 mm/s i 30 fps przemieszczenie między klatkami wynosi 1,33 mm.
  100 ms wieku pomiaru to jednak 4 mm przebytej drogi. 30 fps detekcji 30 tagów
  na nieznanym modelu Pi wymaga pomiaru. Prędkość liczyć z pozycji i znaczników
  czasu ekspozycji, z filtrowaniem; kierunek nadwozia brać z tagu także na postoju
  i przy cofaniu, nie wyłącznie z kierunku ruchu.

Proponowany przepływ: obraz → detekcja ID/narożników → kalibracja i XY/kąt
→ śledzenie/prędkość/jakość → centralne reguły ruchu → polecenia radiowe.
Ostrość i ekspozycję po ustawieniu należy kontrolować tak, aby nie zmieniały
geometrii lub czytelności obrazu w czasie. Pełne rozpoznanie po przestawieniu
wymaga widocznego tagu. Brak wyboru kamery i brak zmiany wymogu dokładności.
