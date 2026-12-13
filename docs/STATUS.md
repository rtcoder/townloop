# Stan projektu

Aktualizacja: 2026-12-13.

**Aktualna mapa: [CT-04 — pełne tory dojazdów, skrętów i rond](../layouts/concepts/compact-town/v04/README.md).**
Na polecenie użytkownika sprawdzono model auta 60 × 28 mm, R70 tylnej osi,
margines 3 mm. Poprawiono osiem dojazdów, przesunięto P1 o 20 mm i usunięto
jego początkową rezerwę 24 mm, dodano około 155 cm² nawierzchni ulicznej.
Zachowano płytę 1200 × 1200 mm, 15 miejsc, 9 budynków i oba ronda Ø210 mm.
Ponowny odczyt potwierdził 95 torów: 30 pełnych manewrów parkowania,
24 połączenia ulic (15 relacji skrzyżowań i 9 połączeń łuków), 18 relacji rond,
23 tory pasów. Wyznaczono postoje STOP poza ulicą i sprawdzono mijanie poza
obszarami podejść. Wjazdy/wyjazdy parkingowe tylko w prawo; zawracanie na rondach.
Kolizyjne obwiednie wymagają rezerwacji, krótkie S08/S13 wspólnej rezerwacji
sąsiednich obszarów. Wynik geometryczny nie potwierdza dynamiki ani prototypu.
Następnie: próba fizyczna skrętu/śledzenia, fazy ruchu i kolejki, wyposażenie.
Bez aplikacji i firmware; wcześniejsze mapy zachowano.

**Poprzednia mapa: [CT-03 — charakter TR-02 na 1,2 × 1,2 m](../layouts/concepts/compact-town/v03/README.md).**
Użytkownik rozstrzygnął gabaryt: 1200 × 1200 mm, 15 miejsc, kręte ulice,
nieregularne skrzyżowania i kilka mniejszych parkingów. Powstał osobny PNG/SVG:
2 ronda, 2 skrzyżowania ze światłami, ulice dwu- i jednokierunkowe, 9 budynków,
4 parkingi po 4 + 4 + 4 + 3 miejsca. Flota nadal 20; pięć aut poza stanowiskami.
Sprawdzono obrysy, graf i 30 lokalnych manewrów parkowania z marginesem 3 mm.
Tory dojazdów, skrzyżowań i właściwe pasy włączenia jeszcze niezweryfikowane;
to następny krok po ocenie mapy. Bez aplikacji, firmware i zmian starszych map.

**Poprzednia preferencja: wygląd i układ [TR-02](../layouts/concepts/town-roads/v02/README.md).**
Użytkownik pokazał ponownie TR-02 i stwierdził, że nadal woli ten obrazek.
Nie rozstrzygnął, czy wracamy do płyty 2800 × 2100 mm, czy przenosimy charakter
TR-02 do mniejszej mapy. Nie przywrócono automatycznie 40 miejsc ani większej floty.
Ocena asystenta: kompaktowe warianty nadmiernie podporządkowano dwóm parkingom;
TR-02 lepiej zachowuje nieregularne kwartały, rozproszone cele i alternatywne trasy.
Następny krok: rozstrzygnąć docelowy gabaryt przed kolejnym rysunkiem.
W tej zmianie zapisano wyłącznie preferencję; wszystkie mapy pozostają bez zmian.

**Poprzedni wariant: [CT-02 — więcej ulic i 15 miejsc](../layouts/concepts/compact-town/v02/README.md).**
Użytkownik zlecił lekkie powiększenie, dodanie ulic i usunięcie 5 stanowisk.
Roboczo dobrano 1200 × 1200 mm, dodano 3 połączenia i drugie skrzyżowanie
z sygnalizacją. P1 ma 8 miejsc, P2 ma 7; auta pozostają 60 × 28 × 25 mm.
Flota nadal 20: pięć aut nie zmieści się na stanowiskach (drogi lub poza płytą).
Sprawdzono obrysy i graf kierunków. Pełne manewry i skręty nadal wymagają kontroli.
PNG, SVG, geometria i raport w nowym katalogu v02; CT-01 zachowano. Bez programu.

**Poprzedni wariant: [CT-01 — dzielnica 1 × 1 m](../layouts/concepts/compact-town/v01/README.md).**
Użytkownik wybrał miasteczko i trasy, roboczo 20 aut 60 × 28 mm,
miejsca dla wszystkich i mniej parkingów. Powstała osobna propozycja PNG/SVG:
jednokierunkowa pętla, dwa skróty, rondo, jedno skrzyżowanie z sygnalizacją,
osiem budynków i dwa parkingi po 10 miejsc. Wcześniejsze mapy zachowano.
Sprawdzono statyczne obrysy i graf kierunków; pełne tory parkowania i skrętów
niezweryfikowane. 20 miejsc nie daje zapasu przy postoju całej floty.
Następnie: ocena układu, weryfikacja manewrów, dopiero później wyposażenie.
Nie powstała aplikacja ani firmware; kamera i zakupy nadal niezatwierdzone.

**Poprzedni temat: [lokalizacja do 1000 zł i prędkości](research/2026-12-13-localization-budget-and-speeds.md).**
Użytkownik dopuścił czujniki na samochodach, ale odrzucił Lighthouse jako za drogi.
Budżet 1000 PLN dotyczy lokalizacji całej floty 30 aut, bez napędu, akumulatorów
i makiety. Brak potwierdzonego zestawu bez kamer z dokładnością 1–3 mm w tej kwocie.
Tania kamera z nadrukami to propozycja do ponownego rozważenia, nie zgoda użytkownika.
Obliczono propozycję prędkości: parking 10–15, łuki 20–30, ulice 40 mm/s;
60 mm/s na prostych dopiero po pomiarach. Pierwsze próby: 20 mm/s.
Opóźnienie, hamowanie i płynność wolnej jazdy niezmierzone. Bez kodu i zmian mapy.
Oceniono rozmowę ze zrzutu: nadruki AprilTag są kandydatem; HDMI nie jest
automatycznie lepsze od CSI/USB. Pełny kadr 4K daje idealnie około 0,97 mm/piksel
i 25 pikseli dla tagu 24 mm, co nie potwierdza 1–3 mm. Kamera z góry preferowana
ze względu na widoczność. Brak decyzji zakupowej; szczegóły w tym samym dokumencie.

**Poprzednie badanie: [lokalizacja bez kamer — dokładność](research/2026-12-13-camera-free-precision-localization.md).**
VIPER: 0,38 mm RMS na osiach w określonej konfiguracji i obszarze, ale przewodowo.
Lighthouse rozróżnia jitter poniżej milimetra od centymetrowego błędu pozycji;
Hawkeye osiąga milimetry w pomiarze odległości, lecz test 100 tagów ma medianę
błędu 3D 19,9 mm. PSD wymaga własnego toru i kalibracji. Żadne z tych źródeł
nie dowodzi 1–3 mm dla całej naszej floty. Brak wyboru, kodu i zmian mapy.
Później dopuszczono czujniki na samochodzie, ale Lighthouse odrzucono kosztowo.

**Poprzednie badanie: [narzędzia do dokładnego śledzenia optycznego](research/2026-12-13-optical-tracking-tools.md).**
Przegląd producentów: OptiTrack PrimeX 41/Motive, Vicon Vero oraz własny układ
Basler a2A4096-30umPRO + Kowa LM12FC24M + AprilTag/OpenCV/ChArUco. Rozróżniono
specyfikacje, geometrię pikseli i rzeczywisty błąd; 1–3 mm na makiecie niepotwierdzone.
Cztery pary Basler/Kowa: 8528 EUR netto samych kamer/obiektywów według stron.
Profesjonalne systemy wymagają wyceny i demonstracji ID 30 małych aut.
Brak wybranego systemu, zakupów, kontaktu z dostawcami i implementacji.

**Wcześniejszy temat: [kamery nad makietą](research/2026-12-12-overhead-camera-localization.md).**
Użytkownik poprosił o opis wcześniej odrzuconego wariantu; nie zatwierdził zmiany
z UWB. AprilTag/ArUco na dachu pozwala odczytać ID i kierunek z jednego znacznika,
także bez zasilania auta. Analiza obejmuje jedną kamerę vs cztery obszary,
rozdzielczość, wysokość dachu, zasłanianie i opóźnienia. Asystent rekomenduje
próbę optyki, jeśli użytkownik dopuści stelaż i nadruki. Brak sprzętowego wyniku
1–3 mm, wyboru kamer, kodu i zmian mapy.

**Wcześniejsza propozycja użytkownika: dwa znaczniki UWB na auto i 16 kotwic.**
`{uid}-front` / `{uid}-back` nieco nad dachem; osiem kotwic na krawędziach,
osiem na budynkach, sygnalizacji i latarniach. [Ocena](research/2026-12-12-localization-options.md)
obejmuje krótki rozstaw i obciążenie 60 znaczników. Para umożliwia pomiar kierunku
na postoju, lecz jego dokładność niepotwierdzona: przy bazie 50 mm i niezależnym
σ poprzecznym 3 mm/punkt przybliżone σ kąta to 4,86°. TDoA to propozycja dla
pełnej konfiguracji; nie wybrano modułów ani protokołu. Następny krok proponowany:
jedno auto z parą znaczników i porównanie 4/8/16 kotwic. Bez kodu i zmian mapy.
ML-01 odrzucony; rozbudowane czujniki w jezdni obecnie nie są rozwijanym kierunkiem.

**Historyczna analiza magnetyki (wariant odrzucony przez użytkownika): [ML-01 — części, gabaryty i dokładność](research/magnetic-localization-v01/README.md).**
Dwie cewki 1812LS i dwa mostki DRV8210 to kandydaci do próby; mieszczą się
w sprawdzonych rezerwach nowych płytek bocznych, minimalny luz po budżecie 0,45 mm.
Nie potwierdzono wiązki, montażu, pola cewki ani dokładności 1–3 mm dla 30 aut.
Potrzebne lokalne odbiorniki indukcyjne w planszy; pełna przykładowa siatka co
50 mm oznacza 2451 punktów. Prosty odczyt kolejny jest za wolny; wariant pięciu
nośnych daje teoretycznie 60 ms/ramkę przed narzutem. Następny krok proponowany:
jedna cewka i tor RX, potem próbka ośmiu odbiorników i jeden kompletny samochód.
Bez programowania, zmian mapy, zakupów i zatwierdzenia technologii.

**Nowy temat: [komunikacja auto–plansza i lokalizacja](research/2026-12-12-vehicle-board-communication.md).**
Użytkownik ustalił centralne decyzje, wykonawcze auta z unikalnym ID, czujniki
w planszy i samoczynne rozpoznanie po przestawieniu. Odrzucił kamery nad makietą
oraz obowiązkową ponowną rejestrację na wydzielonym stanowisku.
Propozycje do porównania: kodowane IR pod autem z matrycą fotodetektorów albo
aktywny znacznik magnetyczny. Rekomendacja asystenta: najpierw próba wykonalności
IR na próbce nawierzchni; wybór materiału/technologii jeszcze niezatwierdzony.
Kandydat komunikacji: BLE, dwie bramki po 15 aut; wydajność niezmierzona.
Nie potwierdzono dokładności 3 mm, pokrycia całej planszy, identyfikacji
wyłączonych aut ani gabarytu dodatkowych nadajników. Bez zmian mapy i bez kodu.


Użytkownik zaproponował też osiem punktów pomiaru odległości na obwodzie.
Analiza multilateracji dopisana do dokumentu: nadmiarowość pomaga, lecz nie
potwierdza milimetrowej dokładności. UWB jest kandydatem do badania; pojedynczy
znacznik nie określa orientacji stojącego auta. Brak decyzji o technologii.

[Porównanie sześciu opcji lokalizacji](research/2026-12-12-localization-options.md)
obejmuje UWB, ultradźwięki, IR/fotodetektory/PSD, kamery od spodu, aktywne EM
oraz hybrydę. Kamery wewnątrz planszy są osobną, niezatwierdzoną opcją;
kamery nad makietą nadal odrzucone. Żadna metoda nie ma potwierdzonej dokładności
na naszej makiecie. Następny krok: wybór technologii i próbka pomiarowa.

**Aktualny kierunek: [TR-02 — zabudowa, parkingi i dojazdy](../layouts/concepts/town-roads/v02/README.md).**
Użytkownik zaakceptował zestaw obiektów i roboczą płytę **2800 × 2100 mm**,
aby zachować 13 budynków i 40 miejsc. Dodano dwa osiedla, zakład, centrum,
komisariat i szpital; 6 parkingów z osobnymi wjazdami i wyjazdami. Z04 wolna.
Osie dróg TR-01 powiększono 7/6, zachowując szerokości i topologię sieci.
Starsze mapy pozostają bez zmian. Powstały PNG/SVG oraz statyczne dane geometrii.

Kontrola 80 pełnych manewrów (po dwa na każde stanowisko) przeszła przy
zajętych pozostałych 39 miejscach. Założenia: auto 60 × 28 mm, R70 tylnej osi,
obrysy aut powiększone o 3 mm; stanowiska 76 × 44 mm, alejki 140 mm.
Wszystkie 12 dojazdów mieści obwiednię na właściwym pasie. Minimalny dodatkowy
odstęp od innego powiększonego auta: 7,717 mm, od budynku: 22,949 mm.
Jeden ruchomy pojazd na parking wraz z dojazdami; konflikty z ruchem ulicznym
wymagają rezerwacji. Służby mają własne miejsca, ale wspólne dojazdy parkingów,
bez niezależnego pasa awaryjnego. Nie ma gwarancji natychmiastowego wyjazdu.

Nie potwierdzono sprzętowo R70 ani dokładności prowadzenia. Nie sprawdzono
jeszcze wszystkich skrętów w mieście, równoczesnego ruchu i faz świateł.
Następnie: ocena zabudowy, chodniki/przejścia oraz tory skrzyżowań i rond.
[Pisemna propozycja](plans/2026-12-12-town-buildings-proposal.md) pozostaje
zapisem wcześniejszego etapu; aktualne rozmieszczenie i ograniczenia są w TR-02.
Nadal bez aplikacji, firmware, CAD i wykonywalnej mapy.

Projekt jest na etapie projektowania. Przygotowano infrastrukturę repozytorium:
instrukcje agentów, trwałą dokumentację, workflow Pages, CI i pakowanie wydań.
Testy lokalne obejmują sumy kontrolne, odtwarzalność paczki, pomijanie lokalnych
zmian i kontrolę kompletności. Workflow release wymaga pierwszego rzeczywistego
tagu do potwierdzenia publikacji na GitHub; nie utworzono testowego wydania.

Aktualny plan pierwszego miasta to [wariant 04 — wymiary i manewry](../layouts/concepts/v04/README.md).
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
modele do druku ani schematy wykonawcze. Nie wybrano stosu aplikacji; architektura
pojazdów to własny napęd i aktywny skręt, z mechaniką do dopracowania.
Strona Pages jest informacją o projekcie, nie symulatorem.

Przegląd sprzętu: [wykonalność samochodu i porównanie napędów](research/2026-12-09-vehicle-feasibility.md).
Nie zatwierdzać jeszcze 45 × 22 mm: małe części istnieją, ale nie dobrano kompletnej
mechaniki i ogniwa o odpowiednim prądzie. Sprawdzony LiPo 70 mAh / 70 mA odpada
przy badanym silniku i serwie (wstępny szczyt około 560 mA). Rekomendacja asystenta:
własny napęd i aktywny skręt w każdym aucie. Wspólny łańcuch pod makietą nie zapewnia
niezależnego ruchu; osobne wózki wymagają bardziej złożonej infrastruktury.
Obrys 60 × 28 × 25 mm jest tylko alternatywą do próby, nie nowym wymiarem mapy.

Nowsze ustalenie: użytkownik wybrał napęd i aktywny skręt w każdym aucie.
Powstał [układ części 60 × 28 × 25 mm v01](research/vehicle-60-v01/README.md):
rzuty warstw, widok boczny, współrzędne, luzy i bilans zasilania.
Kandydat E-flite EFLB1501S25 (150 mAh 1S, 37,5 × 12,2 × 5,5 mm, 3,75 A)
spełnia nominalny gabaryt i szacowany prąd szczytowy około 0,56 A.
Pozostają niezweryfikowane tolerancje pakietu i wtyku, przekładnia kątowa,
zwrotnice, mocowanie serwa i własna PCB. To koncepcja, nie gotowa lista zakupów.
Mapa pozostaje bez zmian; jej poprzednie wyniki nie obejmują większego auta.

Aktualne dopracowanie: [mechanika v02](research/vehicle-60-v02/README.md).
Wybrano do próby G90M (komplet z silnikiem i osią), przednią oś 31153 i tylne
koła 31155 Ø8,5. Kontrola wybranych obrysów daje luzy kół około 1,2–1,3 mm
po odjęciu budżetu błędu 0,3 mm. Nie potwierdzono pełnej kinematyki, uszu/orczyka
serwa, położenia tylnej osi względem obudowy i tolerancji całego napędu.
Szacowany szczyt gałęzi zasilania wzrasta do około 0,78 A; G90M wymaga
oddzielnej szyny silnika (propozycja 3 V), bo karta ogranicza zasilanie do 4 V.
Sztywna tylna oś wymaga sprawdzenia poślizgu i oporów przy skręcie.

Następny krok sprzętowy: pomiar jednego kompletu G90M/31153/31155 i serwa, zamknięcie
wymiarów zaczepu oraz popychacza, makieta montażowa i próba na stole.
Nie zatwierdzać jeszcze pełnego spasowania ani zakupów całej floty.
Program powstanie po ustaleniu mapy. Docelowy układ cyfrowy i fizyczny ma być wspólny.

Nowa, niezależna koncepcja: [Manhattan Grid MG-01](../layouts/concepts/manhattan-grid/v01/README.md).
Propozycja płyty 1,8 × 1,8 m, siatka 5 × 5 węzłów, 21 skrzyżowań,
8 sygnalizacji, 6 skrzyżowań ze STOP i 7 z pierwszeństwem. Ulice wewnętrzne
jednokierunkowe, obwodnica dwukierunkowa, 36 miejsc parkingowych.
Powstały dwa rysunki PNG/SVG (plan i trasy) oraz dane koncepcyjnego grafu.
Wszystkie 625 par węzłów są osiągalne; najkrótsza trasa 1 km zajmuje 5:28
w zadanym scenariuszu zatoru, szybszy objazd 1,5 km zajmuje 3:00.
To statyczne obliczenia, nie działająca symulacja. Brak kontroli obwiedni
większego auta i manewrów parkingowych na nowej mapie. Pierwszej mapy nie zmieniono.
Następny krok mapy: ocena układu, następnie tory skrętów, parkingi i fazy świateł.

Trzecia, niezależna mapa: [Piotrków PT-01](../layouts/concepts/piotrkow/v01/README.md).
Na podstawie zrzutu użytkownika i historycznej dokumentacji ronda powstał
schemat 2000 × 1600 mm: trzy ronda, Strawa, charakterystyczne obiekty,
36 proponowanych miejsc, trzy sygnalizacje oraz trzy możliwości przejazdu A–B.
Sprawdzono spójność abstrakcyjnego grafu 20 węzłów i 23 odcinków oraz obrysy
parkingów względem jezdni i rzeki. Nie potwierdzono aktualnej organizacji ruchu
w mieście, fizycznych manewrów ani obsługi uciętych końców ulic. Brak skali
geograficznej; parkowanie i światła są propozycją Townloop. Poprzednie mapy bez zmian.
Następny krok: ocena szkicu i dopiero potem tory jazdy oraz granice modelu.

Utworzono cztery skille projektowe w `.agents/skills/`: symulacja, elektronika,
modele do druku i wydania. Zakres i odnośniki są w [SKILLS.md](SKILLS.md)
oraz `AGENTS.md`. Ich istnienie nie zmienia etapu implementacji produktu.
