# Czy samochód 45 × 22 mm pomieści napęd i sterowanie?

Data przeglądu: 2026-12-09. Analiza katalogowa i inżynierska, bez programowania,
zakupów, modelu montażowego CAD i pomiarów fizycznych. Parametry producentów
oddzielono od własnych założeń. Nie jest to zatwierdzony BOM.

## Wniosek

**Nie zatwierdzać jeszcze 45 × 22 mm jako gabarytu produkcyjnego.** Nie ma podstaw,
aby uznać taki samochód za niemożliwy: dostępne są dostatecznie małe układy radiowe,
sterowniki i mechanizmy. Jednak nie potwierdzono kompletnego zestawu, który
jednocześnie mieści się, daje R55, cofa, zapewnia wymagany prąd i pozostawia miejsce
na koła, przekładnię, mocowania oraz przewody. Największe ryzyka to mechanika
skrętu/napędu i akumulator; nie sam mikrokontroler.

Dla funkcji Townloop — niezależne postoje, wybór tras, cofanie na stanowiskach —
rekomendowany kierunek to **własny napęd i aktywny skręt w każdym aucie**, z centralnym
planowaniem ruchu oraz zewnętrznym pomiarem położenia. To rekomendacja asystenta,
nie wybór zatwierdzony przez użytkownika. Nie trzeba instalować komputera pokładowego
klasy Raspberry Pi w każdym modelu: mały MCU ma wykonywać polecenia i zatrzymywać auto
przy utracie sterowania; planowanie miasta pozostaje w centrali.

45 × 22 mm pozostaje ambitnym celem miniaturyzacji. Jeżeli priorytetem będzie łatwe
powielenie 20–30 pojazdów, warto dopuścić próbę obrysu **60 × 28 × 25 mm**.
To propozycja budżetu miejsca na prototyp, nie sprawdzony nowy wymiar ani zapewnienie
zgodności z mapą. Najpierw jedna mechanika i jej zmierzony obrys; dopiero potem
zatwierdzenie wymiarów i ponowna kontrola dróg/parkingów.

## 1. Gabaryt zewnętrzny nie jest przestrzenią montażową

Przy przykładowych ściankach 0,8 mm prostokąt 45 × 22 daje najwyżej **43,4 × 20,4 mm**
wewnątrz. To górna granica przed uwzględnieniem nadkoli, zwężenia karoserii,
podwozia, słupków, zaczepów i luzów. Grubość 0,8 mm jest założeniem obliczeniowym,
nie zatwierdzoną tolerancją druku.

Wariant 04 nie określa wysokości auta. Bez niej nie można rzetelnie potwierdzić
upakowania 3D. Serwo o wysokości 16 mm wymaga dodatkowo przestrzeni na orczyk,
cięgno, podłogę, dach i prześwit. Nadwozie dostawcze/SUV jest łatwiejsze od niskiego
sedana. Układ warstwowy jest możliwy, ale bateria nad płytką nie może dowolnie
przykrywać anteny ani ocierać o ruchome elementy.

[Rysunek porównujący obrysy części](vehicle-component-envelopes.png) pokazuje
każdy element osobno na tle auta. Nie dowodzi ich jednoczesnego montażu.

## 2. Konkretne części i wynik sprawdzenia

| Funkcja / przykład | Dane producenta | Wniosek dla 45 × 22 mm |
| --- | --- | --- |
| Arduino Nano 33 BLE | 45 × 18 mm [S1] | Płytka zajmuje całą długość zewnętrzną. Nie mieści się w przyjętym wnętrzu; zachować do prób poza autem. Dokładna odmiana posiadanej płytki wymaga sprawdzenia. |
| Seeed XIAO nRF52840, bez goldpinów | 21 × 17,8 mm [S2] | Sama płytka mieści się w rzucie, lecz zostawia tylko 2,6 mm łącznej rezerwy szerokości w wnętrzu 20,4 mm. Nie potwierdza miejsca na koła, napęd i akumulator; USB i przewody zwiększają gabaryt 3D. |
| MCU + radio u-blox ANNA-B112, wariant open CPU | 6,5 × 6,5 × 1,2 mm; 1,7–3,6 V [S3] | Własna płytka ma realny potencjał miniaturyzacji. Potrzebuje zasilania, antenowego obszaru wolnego, pól programowania i elementów pomocniczych; rozmiar modułu nie jest rozmiarem całej elektroniki. |
| Mostek H TI DRV8837 | Obudowa WSON 2 × 2 mm; VCC 1,8–7 V, VM 0–11 V [S4] | Napęd przód/tył jest możliwy z 1S. Konieczne własne PCB, kondensatory i kontrola obciążenia; nie zasilać silnika z GPIO. |
| Pololu 2358, przekładnia 136:1 | Korpus około Ø6 × 19 mm, wystający wał; 3–6 V. Przy 6 V: 500 obr./min bez obciążenia, 45 mA bez obciążenia i 400 mA przy zatrzymanym wirniku [S5] | Korpus pasuje wzdłuż auta. To nie kompletna napędzana oś: potrzebne mocowanie i przeniesienie obrotów na koła, np. przekładnia kątowa. Montaż w poprzek jest bardzo ciasny po doliczeniu wału, łożyskowania i kół. |
| Serwo Pingzheng PA030120-01 | 13,5 × 6,2 × 16 mm, 1,7 g; 2,8–4,2 V; 75 ±10 mA bez obciążenia, 250 ±10 mA przy zatrzymaniu [S6] | Pasuje jako pojedyncza bryła, nie jako pełny układ skrętu. Wymaga orczyka, cięgna, zwrotnic, luzów i sprawdzenia siły przy skręcie na postoju. |
| TinyCircuits LiPo 70 mAh | 15 ±3 × 15 ±2 × 5 ±0,5 mm; maks. ładowanie i rozładowanie 70 mA [S7] | Gabarytowo obiecujący, **odrzucony dla powyższego zestawu napędu i serwa z powodu prądu**. Sam serwomechanizm może przekroczyć 70 mA. Nie kupować jako dobranego zasilania. |

Powyższe produkty są punktami odniesienia, nie listą zakupów dla całej floty.
Dokumentacja nie oznacza potwierdzonego stanu magazynowego ani pomiarów egzemplarza.
Szczególnie serwo wymaga potwierdzenia wymiaru z mocowaniem i orczykiem oraz
parametrów wejścia PWM. Starsze serwa Spektrum A2005 rozważano jako przykład
miniaturyzacji, ale producent oznacza je jako niedostępne — nie są podstawą projektu.

## 3. Skręt R55 jest wymaganiem mechanicznym

Dla rozstawu osi 27 mm model pojedynczego koła daje atan(27/55) = **26,15°**.
Rzeczywiste koła wymagają różnych kątów. Przy założonym rozstawie środków kół 16 mm
idealna geometria Ackermanna daje około **29,88° wewnątrz i 23,20° na zewnątrz**.

Przykład własnego obliczenia: koło Ø8 mm, szerokość 2 mm, rozstaw środków 16 mm,
oś obrotu zwrotnicy przechodząca w rzucie przez środek koła. Zewnętrzny obrys
skręconego koła sięga około 8 + 4 sin(29,88°) + 1 cos(29,88°) = 10,86 mm od osi auta.
Daje to tylko około **0,14 mm** do granicy szerokości 22 mm po tej stronie.
To nie zatwierdzona konstrukcja: przesunięcie osi zwrotnicy, luzy i odkształcenia
mogą ten zapas zlikwidować. Przy rozstawie 18 mm analogiczna skrajna pozycja
przekracza połowę szerokości auta. Potrzebne nadkola i pomiar pełnej obwiedni kół.

Sam zakres obrotu serwa nie gwarantuje R55. Trzeba określić długości ramion,
położenia przegubów i przełożenie cięgna. Cofanie oraz skręt na postoju są warunkami
mapy v04, więc nie można zastąpić mechanizmu rozwiązaniem działającym tylko w przód
bez ponownej analizy układu parkingów.

## 4. Bilans prądu i napięć

To bilans wstępny dla przykładowych części, nie wynik pomiarów:

| Obciążenie | Oszacowanie / warunek |
| --- | --- |
| Silnik przy rozruchu / zablokowaniu, 4,2 V | Około 400 × 4,2/6 = **280 mA**, z przybliżonej zależności producenta [S5] |
| Serwo przy zablokowaniu | Do około **260 mA** z podanej tolerancji [S6]; warunki prądowe strony wymagają potwierdzenia |
| MCU, radio, regulator i drobne obciążenia | Robocza rezerwa **20 mA**, nie pomiar ani maksymalna specyfikacja |
| Suma przypadku jednoczesnego rozruchu / blokady | Około **560 mA**; do doboru ogniwa przyjąć co najmniej **0,6 A chwilowo**, potem zweryfikować czas impulsu i zapas pomiarem |
| Rezerwa ciągłego poboru dla pierwszej próby | **0,2 A**; nie dopuszcza ciągłego blokowania silnika lub serwa |

Ogniwo 70 mAh z limitem 70 mA nie spełnia tych warunków. Dla przykładowego 100 mAh
0,2 A oznacza 2C, a 0,6 A — 6C. Potrzebne jest ogniwo z odpowiednimi udokumentowanymi
limitami, wymiarami maksymalnymi, ochroną i dopuszczalnym czasem impulsu. **Nie
wybrano jeszcze takiego ogniwa mieszczącego się w kompletnym aucie.** Brak doboru
nie dowodzi, że odpowiednie ogniwo nie istnieje.

Hipotetyczne 100 mAh przy 80% użytecznej pojemności i średnim poborze 80–180 mA
daje około **27–60 minut jazdy**. To ilustracja zależności, nie obietnica czasu pracy.
Postój może znacznie zmniejszać zużycie, jeśli serwo i napęd są wyłączane; stan
czuwania 20–30 aut i obsługę ładowania trzeba również uwzględnić.

LiPo 1S ma do 4,2 V. Serwo i silnik z tabeli dopuszczają takie napięcie,
ale moduł ANNA-B112 wymaga regulatora do maks. 3,6 V — nie podłączać go bezpośrednio
do ogniwa. Roboczo można rozważyć szynę logiczną 3,0 V; szczegóły LDO i spadków
pozostają otwarte. Dla DRV8837 VCC z tej samej szyny daje zgodne poziomy logiczne.
PWM serwa musi zostać sprawdzone z tym poziomem; opis produktu nie podaje progu wejścia.

Mostek H nie rozwiązuje automatycznie limitu prądu małego ogniwa: jego zabezpieczenie
nadprądowe nie jest regulatorem prądu odpowiednim dla akumulatora 70 mA. Potrzebne
ograniczenie obciążenia, reakcja na zablokowanie i właściwe odłączenie przy rozładowaniu.
Ładowarka i zabezpieczenie ogniwa to różne funkcje. Rozważyć styki ładowania na spodzie
i ładowarki w parkingach; nie rezerwować dużego złącza USB w każdym aucie docelowym.
Nie wybrano zasilacza całej makiety ani układu ładowania.

## 5. Porównanie architektur

Poniższa ocena jest wnioskiem inżynierskim; nie deklaracją kompatybilności gotowych
systemów z Townloop.

| Cecha | Napęd i aktywny skręt w aucie | Własny napęd, prowadzenie drutem/magnesem | Wspólny łańcuch pod makietą | Niezależne wózki / głowice pod makietą |
| --- | --- | --- | --- | --- |
| Co zostaje w modelu | Silnik, przekładnia, serwo, akumulator, MCU/radio | Silnik, akumulator, sterowanie; pasywny układ prowadzący zamiast serwa | Koła, mocowanie magnetyczne; światła wymagają osobnego zasilania | Koła i sprzęgło magnetyczne; orientacja/skręt nadal wymagają rozwiązania |
| 45 × 22 mm | Trudne, własna mechanika i płytka | Łatwiejsze niż aktywny skręt, nadal ciasne | Najłatwiejsze upakowanie samej karoserii | Łatwe upakowanie karoserii; trudna infrastruktura |
| Niezależna prędkość / STOP | Tak, po wdrożeniu sterowania | Tak, po sterowaniu napędem każdego auta | Nie dla aut stale sprzężonych z jednym łańcuchem | Tak przy niezależnych napędach |
| Zmiana trasy | Bez fizycznych zwrotnic, z pomiarem pozycji | Zwrotnice w drodze i ustalone trasy | Potrzebne osobne obwody/przejęcia, odłączanie lub specjalna mechanika | Sieć torów ze zwrotnicami albo swobodne głowice XY |
| Parkowanie i cofanie z v04 | Najlepsza zgodność funkcjonalna, mechanika do sprawdzenia | Zwykła przednia prowadnica nie daje potwierdzonego cofania; przebudowa prowadzenia lub parkingów | Cofnięcie łańcucha rusza pozostałe sprzężone auta; brak niezależnego manewru | Możliwe warunkowo; trudne przejęcie, orientacja i cofanie bez poślizgu |
| Obsługa 20–30 aut | 20–30 mechanizmów i akumulatorów; wspólny projekt elektroniki | 20–30 napędów/akumulatorów + wyposażenie dróg | Proste tanie modele, ale ruch ograniczony do wspólnych przebiegów | Można mieć mniej napędów niż modeli tylko przy skutecznym rozłączaniu/przejęciu |
| Zmiana mapy / dostęp serwisowy | Najprostsza zmiana powierzchni; serwis wyjętego auta | Przebudowa drutów i zwrotnic | Przebudowa ukrytego obwodu, dostęp od spodu | Wózki, tory, przewody i podpory mogą kolidować pod płytą |
| Główne ryzyko | Miniaturyzacja, zasilanie i dokładność jazdy | Cofanie, rozjazdy i ciasne promienie | Brak niezależności aut | Złożoność mechaniczna, sprzęgło i orientacja pojazdu |

### Rzeczywiste systemy jako punkty odniesienia

**FALLER Car System** ma własny napęd w aucie, prowadzenie po drucie i zwrotnice;
nie jest systemem ciągnącym auta spod płyty. Producent podaje w katalogu zalecenie
minimalnego promienia 150 mm dla płynnego ruchu wszystkich pojazdów systemu [S8].
Nie jest to dowód, że każdy mały model potrzebuje dokładnie R150, ale nie pozwala
uznać R55 i mapy v04 za zgodne z gotowym systemem. Tor drutu i tor tylnej osi
też nie są tym samym. Typowe parkowanie przez odcięcie napędu na odcinku
nie jest równoważne cofaniu ze stanowiska prostopadłego.

**Magnorail Gen3** napędza łańcuch z magnesami pod powierzchnią [S9]. Producent
zaleca pokrycie około 0,5 mm maks.; podaje promień łańcucha większy niż 60 mm,
a w poradach dotyczących oporów i zacięć zaleca minimum 80 mm [S10]. Dlatego
nie przyjmować, że gruba płyta 3–10 mm i łuki odpowiadające R55 z mapy zadziałają.
Promień łańcucha nie jest promieniem tylnej osi samochodu. Przydaje się do animacji
pieszych/rowerów lub powtarzalnego przejazdu, lecz wspólny napęd nie spełnia sam
wymagań niezależnych samochodów, korków i parkowania.

### Co faktycznie znaczy „napęd pod makietą”

- **Jedna głowica XY** z przełączanym sprzęgłem poruszy jedno sprzężone auto naraz.
  Może obsłużyć wiele zaparkowanych modeli kolejno, jeśli potrafi się rozłączyć,
  przejechać bez poruszenia innych i przejąć następny. Przełączanie wymaga np.
  opuszczania magnesu lub elektromagnesu — nieruchomy magnes nie znika po parkowaniu.
- Dla kilku aut jadących jednocześnie potrzeba kilku niezależnych mechanizmów.
  Pełnowymiarowe bramki XY w jednej płaszczyźnie mogą się blokować; ich piętrowanie
  zwiększa odstęp magnesu od drogi. To nie prosty zakup „kilku silników”.
- Małe niezależne wózki na torach lub roboty pod płytą mogą rozwiązać część problemów,
  ale same wymagają napędu, zasilania, pozycjonowania i planowania mijania. Rozstaw
  miejsc 36 mm i osi pasów 45 mm ogranicza szerokość sąsiadujących wózków.
- Jeden magnes może ustalać położenie punktu, ale nie gwarantuje właściwego kąta auta.
  Przy cofaniu pasywne koła skrętne mogą się źle ustawiać. Dwa magnesy/sprzęgło
  ustalające kąt nie zastępują automatycznie poprawnej kinematyki kół — może wystąpić
  boczne szorowanie. Wymagany test przód/tył po łuku z rzeczywistymi kołami.
- Siła sprzęgła zależy od szczeliny, materiału drogi, masy i tarcia. Ruch głowicy
  nie jest dowodem ruchu auta: potrzebna detekcja zerwania sprzężenia.

Napęd pod makietą przenosi trudność z 30 małych aut do rozbudowanej maszyny pod drogą.
Jest rozsądny przy uproszczonym ruchu pokazowym; przy obecnych wymaganiach nie jest
oczywistym skrótem do łatwiejszej budowy.

## 6. Łączność, lokalizacja i posiadane płytki

- Raspberry Pi może planować ruch i przetwarzać obraz kamery nad makietą; model Pi
  i wymagane osiągi pozostają do sprawdzenia. Kamera z identyfikatorami aut to
  propozycja ograniczenia elektroniki lokalizacyjnej w modelach, nie potwierdzenie
  dokładności 3 mm. Wymaga kalibracji, widoczności znaczników i pomiaru opóźnień.
- MCU w aucie steruje silnikiem i skrętem, monitoruje zasilanie oraz sam zatrzymuje
  napęd po utracie poleceń. Potwierdzenie odebrania rozkazu nie oznacza wykonania ruchu.
- BLE lub inne radio 2,4 GHz nadaje się do dalszych prób; nie zakładać, że dowolny
  moduł/bramka obsłuży 30 równoczesnych połączeń z potrzebnym opóźnieniem. Reklamowany
  limit 20 połączeń ANNA-B112 dotyczy jego zastosowania jako centrali, nie liczby
  takich modułów możliwych w całym mieście [S3]. Konfiguracja bramki wymaga osobnego doboru.
- NFC nie jest kandydatem do ciągłego sterowania całą makietą; ewentualnie identyfikacja
  przy postoju. Nie rozstrzygamy protokołu w tym przeglądzie.
- Uno i posiadane Nano mogą służyć do prób na stole lub obsługi urządzeń stałych.
  Żadnej z tych płytek nie przyjmujemy jako wyposażenia każdego auta 45 × 22.

## 7. Następny krok przed zatwierdzeniem mapy

Rekomendowana kolejność, nadal bez zamawiania floty:

1. Wybrać jeden wzorzec podwozia: napędzana tylna oś, aktywnie skręcana przednia,
   cofanie. Zmierzyć potrzebną wysokość, orczyk, przekładnię i pełen skręt kół.
2. Przygotować montażowy rzut/przekrój z dokładnymi częściami. Porównać obrys
   45 × 22 z luźniejszym 60 × 28; większego wariantu nie wpisywać jeszcze do mapy.
3. Wybrać rzeczywiste ogniwo według prądu i wymiarów maksymalnych, nie tylko mAh.
   Do wstępnej mechanicznej próby można użyć ograniczonego prądowo zasilania
   przewodowego i testera serwa, z elektroniką sterującą poza podwoziem.
4. Zmierzyć R w obu kierunkach, obrys przód/tył, prąd rozruchu i skrętu, błąd
   zatrzymania oraz zdolność wyjazdu przy zajętych sąsiednich stanowiskach.
5. Dopiero po pozytywnej próbie upakować elektronikę i akumulator, zmierzyć czas
   pracy oraz rozrzut parametrów. Następnie zatwierdzić gabaryt i ponowić kontrolę mapy.

Jeżeli wybierzemy większe auto, miejsce 60 mm nie pomieści 60 mm długości z zapasem
po 3 mm: potrzeba co najmniej 66 mm już dla samego postoju. Manewry i skręty wymagają
osobnego przeliczenia. Nie deklarujemy zachowania wszystkich 34 miejsc na 1 m².
Mapa v04 pozostaje historycznym, warunkowo poprawnym rzutem dla 45 × 22 i R55;
nie zmieniono jej geometrii w tym przeglądzie.

## Źródła producentów

Odczyt: 2026-12-09. Dane internetowe nie zastępują pomiarów próbek. Nie skopiowano
zewnętrznych rysunków ani modeli do repozytorium; ilustracja obrysów jest własna.

- [S1 — Arduino Nano 33 BLE, wymiary](https://store.arduino.cc/collections/maker-solutions/products/arduino-nano-33-ble).
- [S2 — Seeed XIAO nRF52840, opis sprzętu](https://wiki.seeedstudio.com/XIAO_BLE/).
- [S3 — u-blox ANNA-B112 open CPU, wymiary i zasilanie](https://www.u-blox.com/en/product/anna-b112-open-cpu).
- [S4 — TI DRV8837, dokument SLVSBA4F, rewizja F, kwiecień 2021](https://www.ti.com/lit/ds/symlink/drv8837.pdf).
- [S5 — Pololu 2358, parametry napędu](https://www.pololu.com/product/2358) oraz [rysunek mechaniczny z 2016-03-16](https://www.pololu.com/file/download/sub-micro-plastic-planetary-gearmotor-dimension-diagram.pdf?file_id=0J754).
- [S6 — Pingzheng PA030120-01, gabaryt, napięcie i prądy](https://en.pz-servos.com/products_detail1/7.html).
- [S7 — TinyCircuits 70 mAh, maksymalne wymiary i prąd](https://tinycircuits.com/products/lithium-ion-polymer-battery-3-7v-70mah).
- [S8 — FALLER Car System, katalog 2022 EN, strony 27 i 30](https://medien.faller.de/xs_db/DOKUMENT_DB/www/_blaetterkatalog/epaper-FALLER_Car_System_2022_EN/index.html).
- [S9 — Magnorail Gen3, zasada działania](https://www.magnorail.com/en/introduction-magnorail-generation-3/).
- [S10 — Magnorail FAQ, powierzchnia, promienie i ograniczenia mechaniki](https://www.magnorail.com/en/frequently-asked-questions/).
- [Uzupełnienie — Spektrum A2005: produkt niedostępny](https://www.spektrumrc.com/product/spektrum-a2005-ultra-micro-analog-1.8g-linear-aircraft-servo/SPMSA2005.html).
