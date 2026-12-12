# Lokalizacja magnetyczna ML-01 — wykonalność

2026-12-12. Analiza i propozycja próby, nie zatwierdzony układ wykonawczy.
Bez programowania, zmian mapy, zakupów i pomiarów fizycznych.
Punkt odniesienia: [auto v02](../vehicle-60-v02/README.md), TR-02 2800 × 2100 mm.

## Wniosek

Aktywne znaczniki magnetyczne warto sprawdzić na stole. Małe części mieszczą
się w wybranych obrysach auta 60 × 28 × 25 mm, ale potrzebują nowych płytek
bocznych. Nie potwierdzono montażu całego samochodu ani użytecznego pola cewki.
**Nie ma podstaw do obietnicy błędu 1–3 mm dla 30 samochodów.** Rozdzielenie
ich ID jest łatwiejsze niż równoczesne uzyskanie dokładności, orientacji i małego
opóźnienia. Największy koszt/złożoność to gęsta infrastruktura odbiorcza planszy.

## Zasada działania i identyfikacja

W każdym aucie dwie aktywne cewki F/R, w stałych, zmierzonych pozycjach.
Plansza mierzy amplitudy/fazy ich zmiennego pola w wielu odbiornikach i dopasowuje
model pola do pozycji oraz orientacji. Nie mierzy bezpośrednio odległości.
Wysokość cewek i ich osie magnetyczne są częścią kalibracji. Dwa znaczniki
rozróżniają przód/tył również na postoju; nie wymagają jazdy próbnej.

Radio przydziela czas i częstotliwość nadawania. Powiązanie sygnału z autem
musi być potwierdzone kodowanym ID/sesją lub indywidualnym wyzwoleniem z nonce.
Sama częstotliwość nie jest trwałym ID. Po uruchomieniu wszystkie auta czekają,
centrala odpytuje znane urządzenia i lokalizuje ich odpowiedzi. Po przestawieniu
powtarza akwizycję w całym obszarze pokrytym odbiornikami, bez stanowiska rejestracji.
Nieznane/zdublowane ID, utrata synchronizacji i niejednoznaczny pomiar blokują ruch.

Aktywny znacznik wymaga zasilania: wyłączonego auta nie rozpoznamy tą metodą.
Czujniki tylko pod ulicami nie spełnią dosłownego wymogu odczytu w dowolnym miejscu
planszy. Cały dopuszczony obszar odstawienia auta musi mieć pokrycie pomiarowe.
Radio i watchdog pozostają w aucie, obliczanie tras i pozycji w centrali.

## Części do pierwszej próby

To BOM badawczy. Nie jest listą do zamówienia dla całej floty ani gotowym schematem.

| Element | Ilość | Kandydat i wymagania |
| --- | ---: | --- |
| Cewka nadajnika | 2/auto | Coilcraft **1812LS-105XJRC**, 1 mH, DCR maks. 44 Ω, Irms 50 mA; korpus maks. 4,95 × 3,81 × 3,43 mm + do 0,152 mm opcjonalnego lutowia [1] |
| Sterownik cewki | 2/auto | **DRV8210DSGR**, WSON-8 2 × 2 mm; oddzielne VM/VCC, mostek H, PH/EN albo PWM [2] |
| Ogranicznik prądu | 2/auto | 150 Ω, 1%, 1206, ≥0,25 W, po jednym szeregowo z każdą cewką |
| Odsprzęganie | zestaw/auto | 100 nF przy zasilaniach mostków, lokalnie 1–4,7 µF; wartości i rozmieszczenie do projektu PCB |
| PCB boczne | 2/auto | Własne 32 × 4,6 × 0,6 mm: nadajniki oraz sterowniki; sprawdzono rezerwy, nie routing |
| Odbiornik indukcyjny TL-RX-01 | 8/próbkę | Własna cewka powietrzna: początek prób N=100, średnia średnica 20 mm, drut Cu emaliowany Ø0,10 mm; około 6,3 m drutu/szt. plus wyprowadzenia |
| Wzmacniacz odbiornika | 8/próbkę | **OPA2320AIDGKR**, po dwa wzmacniacze na tor; filtracja, wzmocnienie i polaryzacja do dobrania [3] |
| Przetwornik | 1/próbkę | **ADS131M08**, 8 kanałów równoczesnych, 24 bity, do 32 kS/s, SPI; do pracy laboratoryjnej dostępny ADS131M08EVM [4] |
| Akwizycja i synchronizacja | 1/próbkę | **NUCLEO-G474RE** jako kandydat sterownika pomiarów; wspólny zegar ADC i sprzętowe znaczniki czasu [5] |
| Zasilanie i wzorce | zestaw | Stabilne 3,3 V dla torów analogowych, zegar zgodny z ADC, pozycjoner XY i wzorzec obrotu, oscyloskop/generator na czas prób |

1812LS jest **cewką katalogową, nie certyfikowaną anteną lokalizacyjną**.
Indukcyjność nie mówi, jak silne będzie pole na zewnątrz. Producent nie podaje
kalibrowanego momentu magnetycznego ani charakterystyki przestrzennej.
Najpierw pomiar pola, osi, liniowości rdzenia i strat przy wybranej częstotliwości.
Irms jest wskaźnikiem nagrzewania, nie gwarancją nienasycania rdzenia.
Jeśli wynik będzie słaby, potrzebna własna cewka na pręcie ferrytowym albo większy
nadajnik; jego gabaryt trzeba sprawdzić od nowa. Nie zastępować cewką ekranowaną
przetwornicy — jej pole rozproszone jest celowo ograniczane.

TL-RX-01 jest propozycją uzwojenia, nie kupowanym modelem ani gotowym plikiem druku.
Dla 8 sztuk potrzeba około 51 m drutu + zapas. Trzeba zmierzyć R/L i geometrię
każdej sztuki. Zwykły cyfrowy czujnik Halla typu „magnes obecny/nieobecny” nie
zastępuje analogowego pomiaru pola potrzebnego do interpolacji pozycji.

Schemat funkcjonalny:

```text
LiPo 1S → VM mostka H → rezystor 150 Ω → cewka → drugi zacisk mostka
logika 3 V → VCC mostka; timer MCU → PH/EN; wspólna masa auta
pole → cewka RX → wzmacniacz/filtr → ADC → sterownik pomiarów → Raspberry Pi
```

Powielenie gałęzi F/R. Sterowniki nadajników są osobne od istniejącego mostka
napędu. Pi liczy pozycję; nie zastępuje sprzętowego taktowania ADC. Model Pi
pozostaje nieustalony. Uno może pomóc w wolnej próbie wzbudzania, ale nie jest
zatwierdzonym kontrolerem pełnej akwizycji. Nie wybrano pinów MCU: konieczny audyt
wolnych GPIO/timerów, radia, serwa i napędu przed schematem wykonawczym.
Tor ADC wymaga sprawdzenia zakresu różnicowego, common-mode, filtracji i opóźnienia
filtra cyfrowego. 24 bity na etykiecie nie oznaczają 24 bitów użytecznej dokładności.

## Miejsce w samochodzie

![Rezerwy elementów](packaging.png)

Współrzędne jak w v02: X od przodu do tyłu, Y od osi auta, Z nad nawierzchnią.

| Obrys / element | X [mm] | Y [mm] | Z [mm] |
| --- | --- | --- | --- |
| Wnętrze nadwozia | 0,8…59,2 | −13,2…13,2 | do 24,2 |
| Istniejąca PCB z częściami | 11,5…44,5 | −11,5…11,5 | 12…15 |
| Rezerwa komory baterii | 20…59 | −7,1…7,1 | 16,5…23,5 |
| Nowa PCB cewek | 24…56 | 7,85…12,45 | 16…16,6 |
| Nowa PCB sterowników | 24…56 | −12,45…−7,85 | 16…16,6 |
| Cewka F, środek XY | 27 | 10,15 | korpus 16,6…20,182 |
| Cewka R, środek XY | 53 | 10,15 | korpus 16,6…20,182 |
| Rezerwa części płytki sterowników | 24…56 | −12,45…−7,85 | 16,6…20,2 |

Rozstaw F/R = **26 mm**. Płytki mają po 0,75 mm do komory baterii i ściany,
po odjęciu wspólnego budżetu błędu 0,3 mm zostaje **0,45 mm**. Nad starą PCB
jest 1 mm, po budżecie 0,7 mm. Nad cewką około 4,02 mm do dachu.
Sama nowa PCB + cewka + lutowie to 4,182 mm, więc **nie mieści się w starej
rezerwie wysokości elektroniki 3 mm**. Pod podwoziem także nie ma takiego miejsca.

Sprawdzenie dotyczy prostopadłościennych obrysów. Nie ma jeszcze projektu ścieżek,
mocowań, przewodów, serwisu i kompletnego CAD. Boczne korytarze były rozważane
na przewody: ich zajęcie wymaga ponownego ułożenia wiązki. Trzeba zachować
strefę anteny BLE. Nie potwierdzono, że obie płytki dadzą się zmontować w tych
rezerwach. Bliskość metalowej obudowy baterii, osi, silnika i miedzi PCB może
odkształcać pole; nie wolno uznać samego dopasowania obrysów za zgodność pomiarową.

## Prąd i częstotliwość — założenia prób

Początek badań: 4–6 kHz, bez rezonansu, wzbudzanie naprzemienne mostkiem H.
To nasz wariant badawczy, nie częstotliwość skopiowana z publikacji [6].
VM z LiPo 1S, VCC z projektowanej szyny logiki 3 V; dotychczasowe zasilanie silnika
nie zmienia się. Mostek nie stabilizuje prądu. Rezystor 150 Ω ogranicza prąd
przy 4,2 V do około 28 mA (28,3 mA przy tolerancji −1%), nawet pomijając DCR.
Rezystor wydzieli wtedy około 0,119 W, stąd zapas do 0,25 W.
Przy 3,7 V, 44 Ω DCR i około 1 Ω mostka wychodzi około 19 mA w stanie ustalonym;
to przykład, bo DCR jest maksimum, a prąd zmienny zależy też od L i strat rdzenia.

Dwie cewki włączone naraz dodają do około 57 mA w tym uproszczonym ograniczeniu.
Do wcześniejszej sumy szczytów gałęzi około 0,78 A daje to około 0,84 A przed
pełnym przeliczeniem przetwornic, logiki i radia. To nie pomiar prądu baterii.
W proponowanym harmonogramie aktywna jest najwyżej jedna cewka danego auta.
Dwa impulsy po 4 ms na ramkę 60 ms oznaczają 13,3% wypełnienia: dla 19 mA
około 2,5 mA średnio na wzbudzanie obu cewek, bez pozostałych odbiorników.
Nie wyliczamy z tego czasu pracy samochodu. Przed podłączeniem sprawdzić
przepięcia, temperaturę, prąd w stanie awarii i rozładowanie LiPo.
Zmiany amplitudy z napięciem baterii muszą być mierzone lub estymowane wraz z pozycją.

## Odbiorniki w planszy i skala instalacji

Pierwszy obszar pomiarowy: około 100 × 100 mm z ośmioma kanałami RX, z zapasem
miejsca na same uzwojenia. Wypróbować układ 4 osi Z oraz po 2 osi X/Y — same
równoległe płaskie cewki mogą mieć martwe kierunki. Pozycje i osie kalibrowane.
To osiem odbiorników **lokalnego fragmentu**, nie obwodu całej makiety.

Pole dipola maleje w przybliżeniu jak 1/r³. Przejście z 50 mm do 1 m daje
8000 razy mniejszy sygnał (około 78 dB). Ilustracja dla idealnej własnej cewki
N=50, promień 2 mm, I=20 mA: pole na osi w 50 mm ≈20 nT, w 100 mm ≈2,5 nT.
Cewka RX N=100, promień 10 mm przy 5 kHz dałaby przy jednorodnym polu 20 nT
około 20 µV amplitudy. **To oszacowanie modelu powietrznego, nie wynik 1812LS**;
nie uwzględnia orientacji, zakłóceń i niejednorodności pola na powierzchni RX.

Z tego powodu planować moduły pod powierzchnią, z małym odstępem pionowym.
Materiał niemetaliczny nie ekranuje pola jak blacha, ale grubość zwiększa odległość.
Stalowe śruby, magnes silnika, prądy PWM, serwo i metalizowany pakiet zmieniają
warunki. Kalibracja musi obejmować złożone auto, włączony silnik i sąsiadujące auta.

Liczba czujników zależy od zmierzonego zasięgu. Przykład samej skali kosztu:
pełna siatka co 50 mm na płycie 2800 × 2100 mm ma **57 × 43 = 2451 punktów**.
To jeszcze nie gwarantuje pokrycia; pomiary wielu osi mogą zwiększyć liczbę kanałów.
Rozstaw 100 mm zmniejsza liczbę punktów do 29 × 22 = 638, ale nie dowodzi
wystarczającego sygnału ani dokładności. Ograniczenie do dróg i parkingów oszczędza
sprzęt kosztem rezygnacji z odczytu poza nimi. Nie zatwierdzamy teraz siatki ani BOM
całej planszy. Przy 2451 kanałach, 32 kS/s i 24 bitach surowy strumień to około
1,88 Gbit/s bez narzutu: potrzebne lokalne przetwarzanie i wysyłanie wyników,
nie przesyłanie wszystkiego wolną magistralą do Pi.

## Czy 1–3 mm i 30 samochodów są realne?

W badaniu Santoni i in. [6] sześć ruchomych nadajników i 24 odbiorniki uzyskały
62 pomiary/s; mediana błędu pozycji 3,1 mm, P95 7,1 mm, maksimum 13,8 mm.
Mediana błędu orientacji wyniosła 2,3°. Użyto cewek TX Ø10 mm i częstotliwości
około 182 kHz. To dowód działania zasady, **nie dowód precyzji naszego zestawu**.
Zmniejszamy cewki, zmieniamy tor pomiaru i wymagamy większej floty.

Nasze obliczenia harmonogramu (bez czasu ID, komunikacji i obliczeń):

| Wariant ilustracyjny | Pełna ramka 30 aut, po 2 cewki | Odświeżanie | Ruch przy 40 mm/s w ramce |
| --- | ---: | ---: | ---: |
| Kolejno, 4 ms pomiaru + 1 ms przerwy/cewkę | 300 ms | 3,33 Hz | 12 mm |
| 5 aut naraz na różnych częstotliwościach, 6 grup, F/R kolejno | 60 ms | 16,67 Hz | 2,4 mm |

Przykładowe nośne 4/4,5/5/5,5/6 kHz mieszczą całkowitą liczbę okresów w 4 ms.
Nie dowodzi to separacji: sprawdzić dryft zegarów, przeciek widma, near–far,
harmoniczne mostka, aliasing i ustalanie filtrów. Np. 5. harmoniczna 5,5 kHz
może przy 32 kS/s aliasować w 4,5 kHz bez dostatecznego filtrowania.
1 ms przerwy jest założeniem do testu, nie zmierzonym czasem ustalania.
F/R są mierzone w różnych chwilach — potrzebne wspólne znaczniki czasu
oraz kompensacja ruchu, inaczej zniekształcimy również wyliczony kąt.

Nie wszystkie auta jeżdżą: można częściej mierzyć aktywne, a zaparkowane rzadziej.
Nie wolno jednak wyłączać ich identyfikacji; ręczne przestawienie musi uruchamiać
ponowną akwizycję. Deklarowany czas odzyskania śladu trzeba zmierzyć osobno.
30 aut z kilkoma jadącymi jest łatwiejszym zadaniem niż 30 jednocześnie jadących.

**Pozycja punktu to nie cały obrys auta.** Przy rozstawie cewek 26 mm i niezależnym
odchyleniu poprzecznym 0,5 mm każdej, przybliżone odchylenie kąta wynosi
√2 × 0,5 / 26 ≈1,56°. Dla punktu nadwozia 47 mm od środka pary daje to około
1,28 mm niepewności tylko od kąta. Aby zejść do 1° w tym modelu, potrzeba około
0,32 mm odchylenia każdej cewki. To statystyka przy założeniu niezależności,
nie granica maksymalnego błędu. Dopasowanie wspólnego modelu sztywnego auta
może zmienić ten bilans, musi być zweryfikowane.

W TR-02 zapas 3 mm obejmuje **łącznie lokalizację, orientację i prowadzenie**.
Nie możemy przydzielić całych 3 mm samemu czujnikowi. Dochodzą wiek pomiaru,
poślizg, luz skrętu i hamowanie. Predykcja ruchu pomaga, ale nie zastępuje pomiaru.
Wniosek: 1–3 mm jest celem badawczym; 1 mm dla całej floty szczególnie ambitne.
Nie ma potwierdzenia, że proponowane części i harmonogram ten cel osiągną.

## Próba rozstrzygająca — przed zakupami floty

1. Jedna cewka i jeden odbiornik: zmierzyć sygnał przy odległościach 20–100 mm,
   różnych kątach i prądach, potem z baterią, silnikiem i PCB w docelowych miejscach.
   Odrzucić 1812LS, jeśli pole jest zbyt słabe lub niestabilne.
2. Osiem odbiorników i jeden kompletny samochód: siatka XY, obrót 0–360°,
   zmiany wysokości/napięcia, jazda/cofanie, praca napędu i serwa. Wzorzec pozycji
   o niepewności ≤0,2 mm; osobne punkty kalibracji i niezależnej walidacji.
3. Trzy auta, także zaparkowane obok siebie co 44 mm: brak zamiany ID, zasłaniania
   pomiaru silnym sąsiadem i zależności od włączenia silnika obok. Przestawianie
   i restart bez ręcznej rejestracji, utrata radia, spóźniona ramka i rozładowanie.
4. Próba docelowego obciążenia 30 rzeczywistych nadajników oraz wszystkich modułów
   odbiorczych. Emulacja harmonogramu nie zastępuje pomiaru wzajemnych zakłóceń.
   Test kilku jadących i oddzielnie wszystkich jadących, bez zrównywania tych wyników.

Raportować błąd XY, kąta i obrysu: RMS, P95, P99, maksimum, obszary niepewne,
latencję od próbki do polecenia, liczbę zamian ID i czas ponownej identyfikacji.
Dla deklaracji „1–3 mm” z góry ustalić statystykę i warunki; np. P99 ≤1 mm
pozycji w ruchu to propozycja celu cząstkowego, nie obecny wynik ani gwarancja
całego obrysu. Każdy niewiarygodny wynik ma wywołać zatrzymanie, a droga zatrzymania
musi zmieścić się w rezerwacji ruchu. Dopiero pomiary określą rozstaw RX i prędkość.

## Źródła i ograniczenia

Sprawdzone 2026-12-12, źródła producentów i publikacja badawcza:

1. [Coilcraft 1812LS, Document 106, rysunek rew. 08/08/22](https://www.coilcraft.com/getmedia/1df56443-b7c7-4f17-abaf-470b9bb5eee8/1812ls.pdf).
2. [TI DRV8210, datasheet Rev. B](https://www.ti.com/product/DRV8210).
3. [TI OPA2320, datasheet Rev. F](https://www.ti.com/product/OPA2320).
4. [TI ADS131M08, datasheet Rev. B](https://www.ti.com/product/ADS131M08) i [EVM](https://www.ti.com/tool/ADS131M08EVM).
5. [ST NUCLEO-G474RE](https://www.st.com/en/evaluation-tools/nucleo-g474re.html).
6. [Santoni i in., Sensors 2020, 20(21), 6210](https://www.mdpi.com/1424-8220/20/21/6210), tabele 2–4.

Dane obliczeń: [assessment.json](assessment.json). Rysunek jest schematem rezerw,
nie CAD produkcyjnym ani projektem PCB. Brak gotowego pinoutu, filtrów, prototypu
lub dowodu osiągnięcia dokładności. Nie dodano gotowego komponentu wydania.
