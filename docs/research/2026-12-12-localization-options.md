# Townloop — porównanie opcji lokalizacji

2026-12-12. Propozycje na prośbę użytkownika; żadna technologia nie została
zatwierdzona. Późniejsze ustalenie: użytkownik odrzucił wariant ML-01;
porównanie poniżej zachowuje historię rozważań. Rozwinięcie [analizy komunikacji](2026-12-12-vehicle-board-communication.md).
Bez kodu, zakupów, zmian mapy i obietnicy potwierdzonej dokładności sprzętu.

## Kryteria

Auto 60 × 28 × 25 mm, 20–30 pojazdów w całej flocie, płyta TR-02 2,8 × 2,1 m.
Centrala decyduje o ruchu; auto wykonuje nastawy i może nadawać identyfikację oraz
telemetrię. Pomiar musi obejmować ID, pozycję i orientację także na postoju oraz
odzyskiwać tożsamość po ręcznym przestawieniu bez stanowiska rejestracji.
Czujniki mają być w planszy; kamery nad makietą zostały odrzucone.

Margines 3 mm z kontroli parkingów dotyczy całego błędu prowadzenia obrysu,
nie jedynie rozdzielczości czujnika. Nie znamy jeszcze dopuszczalnej prędkości,
opóźnienia, błędu orientacji ani fizycznej drogi zatrzymania. Żadna sprawdzona
karta produktu nie dowodzi spełnienia całego zadania na naszej płycie.

## Zestawienie

| Opcja | Element na aucie | Infrastruktura planszy | ID po przestawieniu i orientacja | Ograniczenia / ocena |
| --- | --- | --- | --- | --- |
| A. UWB, np. 8 kotwic | Aktywny adresowany moduł UWB | Kotwice na obwodzie, kontroler i harmonogram | ID z radia; pojedynczy punkt nie daje orientacji na postoju | Najprostszy kandydat do próby wariantu użytkownika; brak potwierdzonej dokładności milimetrowej |
| B. Ultradźwięki z adresowanymi nadajnikami | Nadajnik akustyczny i synchronizacja/ID | Odbiorniki w znanych miejscach | ID z przypisanej i weryfikowanej transmisji; kierunek wymaga dodatkowego pomiaru | Odbicia, przesłonięcia, temperatura, prędkość skanowania wielu aut; nie zwykłe czujniki najbliższej przeszkody |
| C. Kodowane IR + fotodetektory lub PSD | Dwa małe emitery IR z kodami ID/F/R | Płytki detektorów albo lokalne głowice PSD z optyką | Odczyt kodu przy pomiarze; dwa rozpoznane punkty dają orientację | Nawierzchnia przepuszczająca IR, kalibracja i ciągłe pokrycie; precyzja do wykazania |
| D. Kamery od spodu, wewnątrz planszy | Kodowany znacznik optyczny pod autem; ewentualnie emitery IR | Kamery, optyka, oświetlenie i obliczenia pod blatem | Znacznik o asymetrycznej geometrii koduje ID i orientację | Osobna opcja do ewentualnego zaakceptowania; wymaga optycznej drogi przez nawierzchnię i miejsca pod nią |
| E. Aktywna lokalizacja magnetyczna/indukcyjna | Kodowany nadajnik/układ cewek | Cewki odbiorcze i analogowy tor pomiaru w modułach | Odczyt kodu lub zweryfikowanej odpowiedzi; orientacja zależy od geometrii cewek | Nieprzezroczysta niemetaliczna nawierzchnia możliwa; wysoki nakład na elektronikę, kalibrację i gabaryty |
| F. Hybryda UWB + dokładny pomiar lokalny | Moduł UWB i znacznik warstwy dokładnej | Kotwice i lokalne moduły IR/EM | Wymaga jednoznacznego powiązania ID obu warstw | Więcej elementów i integracji; pomiar dokładny potrzebny wszędzie, gdzie sam UWB nie zapewnia jazdy, nie tylko na parkingu |

Nakład infrastrukturalny C/E może być znacznie większy od kilku kotwic A/B.
Nie ustalono cen, BOM ani liczby głowic. Rozstaw detektorów nie jest równy błędowi
lokalizacji, a rozdzielczość elementu nie jest dokładnością całej makiety.

## A. UWB — najbliższe pomysłowi ośmiu czujników

Znaczniki UWB identyfikują auta, a pomiary czasu pozwalają wyznaczać pozycję.
Qorvo DWM3001C deklaruje <15 cm dla pozycji 2D; ma 27 × 19,13 × 3,2 mm i obsługuje
TWR/TDoA [1]. To przykład rynkowy, nie dolna granica wszystkich systemów UWB.
Nie dowodzi dopasowania do naszej elektroniki ani prowadzenia auta z marginesem 3 mm.
Osiem kotwic daje redundancję, ale nie usuwa systematycznych błędów i odbić.
Wersja hybrydowa pozostaje możliwa, jeśli koszt dodatkowej warstwy ma uzasadnienie.

## B. Ultradźwięki — odległość z czasu lotu dźwięku

Istnieją systemy pozycyjne z identyfikowanymi nadajnikami. Marvelmind opisuje
około ±2 cm jako dokładność względną/powtarzalność w swoim układzie odniesienia,
nie automatyczną zgodność ze współrzędnymi naszej planszy [2]. Producent wymaga
bezpośredniej drogi propagacji dźwięku w obrębie podmapy [3]. Takie parametry
nie potwierdzają wymaganej dokładności parkowania. Rozmiary gotowych nadajników,
liczba równocześnie obsługiwanych obiektów i ich odświeżanie wymagają doboru.

Własny system może korzystać z krótszych odległości, ale wymaga pomiaru opóźnień,
temperatury, zakłóceń i odbić. Zwykły dalmierz ultradźwiękowy na brzegu wykrywa
przeszkodę; nie identyfikuje automatycznie samochodu stojącego za innym samochodem.

## C. Optyka bez kamer — dwa warianty

**Matryca fotodetektorów:** mierzy amplitudy kodowanego światła docierającego
spod auta. Wymaga rozdzielenia emisji sąsiednich aut i empirycznej kalibracji
pozycji względem wielu kanałów. Interpolacja do milimetrów jest hipotezą do próby,
nie właściwością dowolnej diody IR i dowolnego odbiornika.

**Głowice PSD:** detektor pozycyjny z optyką mierzy położenie plamki świetlnej.
Hamamatsu opisuje PSD 2D jako element mierzący środek ciężkości plamki [4].
Nie jest kamerą i nie czyta sam z siebie nadrukowanego kodu. Przy wielu plamkach
może zwrócić ich wspólny środek: emitery należy rozdzielać w czasie lub sygnale,
z niezależnym odczytem ID. Rozdzielczości na małym detektorze nie wolno przenosić
wprost na milimetry powierzchni obejmowanej przez obiektyw.

Oba warianty wymagają optycznego przejścia przez jezdnię i oznakowanie, braku
martwych pól, obsługi granic modułów oraz pomiaru ruchu między emisjami F/R.
Brud, prześwit, przechył, rozpraszanie nawierzchni i oświetlenie wpływają na wynik.

## D. Kamery od dołu — alternatywa wymagająca doprecyzowania preferencji

Użytkownik odrzucił kamery nad makietą. Nie traktujemy tego jako zgody na kamery
od spodu ani nie wracamy do montażu nad miastem. To inny wariant czujników
zabudowanych w planszy, przedstawiony wyłącznie do porównania.

Kamery obserwują spód aut przez przepuszczającą odpowiednie pasmo nawierzchnię.
Znaczniki wizualne mogą zapewniać tożsamość i orientację; przykładem technologii
jest AprilTag [5]. Jego działanie na wydrukowanym wzorze nie dowodzi czytelności
przez przyciemnioną warstwę drogi. Dla emiterów IR trzeba opracować odczyt kodów
czasowych i rozpoznawanie punktów F/R, zamiast zakładać zwykły odczyt AprilTag.

Ten wariant korzysta z gotowej matrycy obrazowej zamiast projektowania tysięcy
osobnych torów fotodetektorów. Może zmniejszyć nakład na elektronikę, ale wymaga
przestrzeni na optykę, transmisji obrazu i mocy obliczeniowej. Liczba kamer nie
jest ustalona. Dla ilustracji geometrii: pole szerokości 0,6 m i poziomy kąt
widzenia 90° wymagają około 0,3 m odstępu od płaszczyzny. Większy kąt zmniejsza
odstęp kosztem zniekształceń i rozdzielczości na brzegach. Potrzebne zakładki
pól widzenia; drogi i wsporniki nie mogą zasłaniać znaczników.

Nie deklarujemy, że kilka kamer pod cienką płytą obejmie całe 2,8 × 2,1 m
ani że posiadane Raspberry Pi obsłuży wszystkie strumienie w wymaganym czasie.

## E. Aktywny znacznik magnetyczny — kierunek dla nieprzezroczystej jezdni

Odbiorniki mierzą kodowane pole emitowane przez znacznik w samochodzie; centrala
oblicza ID i pozycję. Orientacja wymaga odpowiedniej geometrii nadajnika/odbiorników,
nie wynika z jednego symetrycznego źródła. Trzeba uwzględnić rozmiar i pobór prądu
cewek, silnik, serwo, stalowe części, przewody oraz nakładanie pól sąsiednich aut.

Profesjonalne systemy EM istnieją: NDI Aurora wykorzystuje generator pola,
sensory i elektronikę interfejsową [6]. Bezprzewodowy Polhemus LATUS obsługuje
według producenta do 12 markerów [7]. To przykłady technologii, nie gotowa lista
zakupów dla 30 aut. Ich układy mogą mierzyć pole w ruchomym sensorze, co nie jest
tożsame z wymaganym pomiarem w planszy i prostym nadajnikiem w aucie. Własny
wariant z odwróconym kierunkiem pomiaru pozostaje projektem badawczym.
Nie przenosimy dokładności profesjonalnego urządzenia na samodzielny układ.

## Co nie wystarcza samodzielnie

- RFID/NFC na kilku stanowiskach: daje lokalną identyfikację, nie pełne prowadzenie.
  Rozbudowana matryca anten może wykrywać strefy; sama obecność anten nie dowodzi
  dokładności ani orientacji. Nie wyklucza to specjalizowanych metod fazowych RFID,
  ale takich nie zweryfikowano dla tej makiety.
- Pasywne magnesy i Halle: wykrywanie pola nie dostarcza automatycznie kodu ID.
- BLE RSSI: sama siła sygnału nie jest odpowiednim dowodem pozycji milimetrowej.
- Kilka ToF/lidarów z boku: odległość do powierzchni nie rozstrzyga ID, a auta
  i budynki zasłaniają siebie. Przykładowy VL53L5CX daje strefy 8×8 [8], nie
  pomiar 8 mm ani odczyt numeru samochodu.
- Enkodery/IMU: mogą poprawiać estymację między odczytami, ale nie zapewniają
  niezależnej pozycji absolutnej po ręcznym przestawieniu. Nie są zamiennikiem
  wymaganego pomiaru przez planszę.

## Rekomendacja asystenta

1. **Jeżeli dopuszczalne są kamery wewnątrz planszy:** porównać na jednej próbce
   optykę od spodu z kodowanymi emiterami lub znacznikiem. To kandydat do szybkiej
   weryfikacji, nie zatwierdzona zmiana preferencji użytkownika.
2. **Bez kamer, z nawierzchnią przepuszczającą IR:** próbka detektorów/PSD,
   dwa punkty F/R i kontrolowany odczyt ID. Sprawdzić najpierw 1 auto, potem 3
   ustawione blisko, granicę dwóch modułów i manewr parkowania.
3. **Zwykła nieprzezroczysta nawierzchnia i brak kamer:** badanie aktywnego
   znacznika magnetycznego, ze świadomością znacznie większego nakładu projektowego.
4. **Układ ośmiu punktów na obwodzie:** UWB jako najprostszy do oceny tej architektury,
   lecz nie uznawać go za samodzielny sterownik toru jazdy bez wyniku pomiarów.

W żadnym wariancie nie obiecujemy milimetrowego prowadzenia 30 aut przed próbą.
Warstwa dokładna hybrydy musi obejmować także drogi i skrzyżowania, jeśli błąd
lokalizacji zgrubnej przekracza tam dostępny margines. Przy utracie ID/pozycji:
blokada ruchu i automatyczne ponowne rozpoznanie, bez zgadywania tożsamości.
Aktywne znaczniki wymagają zasilania; odczyt wyłączonego auta nie jest zapewniony.

## Źródła pierwotne, sprawdzone 2026-12-12

1. [Qorvo DWM3001C](https://www.qorvo.com/products/p/DWM3001C).
2. [Marvelmind — znaczenie dokładności ±2 cm](https://marvelmind.com/absolute_relative_accuracy/).
3. [Marvelmind — FAQ i wymaganie widoczności akustycznej](https://marvelmind.com/faq/).
4. [Hamamatsu — zasada działania PSD](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/psd_kpsd9001e.pdf).
5. [University of Michigan — AprilTag](https://april.eecs.umich.edu/software/apriltag).
6. [NDI Aurora — struktura systemu EM](https://www.ndigital.com/aurora/).
7. [Polhemus LIBERTY LATUS](https://polhemus.com/all-trackers/liberty-latus).
8. [ST VL53L5CX](https://www.st.com/en/imaging-and-photonics-solutions/vl53l5cx).

Oceny nakładu i przydatności są wnioskami projektowymi, nie deklaracjami
producentów ani wynikami testów Townloop. Specyfikacji różnych urządzeń nie
należy porównywać jako identycznych metryk błędu w identycznych warunkach.

## 2026-12-12 — czujniki bezpośrednio w jezdni zamiast ML-01

Użytkownikowi nie odpowiada rozwinięty wariant magnetyczny; pyta o stopień
skomplikowania czujników w drodze. Nie wybrał jeszcze rodzaju czujnika.
ML-01 także zakładał odbiorniki w planszy: nowa alternatywa musi określić
technologię i sposób pokrycia, a nie tylko inne miejsce montażu.

| Wariant | Co zapewnia | Złożoność i brakujące funkcje |
| --- | --- | --- |
| Punktowy czujnik odbiciowy IR | Obecność lub przejazd nad punktem | Niska dla jednej sztuki; średnia dla sieci. Sam nie odczytuje ID ani ciągłego XY/kąta |
| Punkty odczytujące kod IR spod auta | ID w znanej strefie, również na postoju w jej zasięgu | Średnia. Między punktami brak niezależnego pomiaru pozycji i skrętu |
| Pokrywające trasę matryce analogowych fotodetektorów + dwa kodowane emitery | Kandydat do XY, orientacji i ID | Wysoka. Kalibracja, optyka, nakładanie pól widzenia, granice modułów, rozdzielenie aut; 1–3 mm niepotwierdzone |

Przykład prostego elementu: TCRT5000 zawiera emiter IR i fototranzystor;
producent podaje maksimum odpowiedzi przy 2,5 mm, nie dokładność pozycjonowania
2,5 mm. To przykład detekcji odbicia, nie wybrana część docelowa.
[Dokumentacja Vishay](https://www.vishay.com/docs/83760/tcrt5000.pdf).
BPW34 to przykład fotodiody do próby odbioru światła spod auta; potrzebuje
wzmacniacza i układu odczytu, nie dostarcza sama cyfrowego ID ani współrzędnych.
[Dokumentacja Vishay](https://www.vishay.com/docs/81521/bpw34.pdf).

Rekomendacja asystenta do oceny: powtarzalne moduły drogowe z odbiornikami IR,
lokalną akwizycją i wspólną magistralą do centrali. Dwa emitery pod autem
wysyłają rozróżnialne ID/F/R; samochód nadal nie planuje trasy. Odczyt czasu
emisji musi być zsynchronizowany i odporny na kolizje sygnałów sąsiednich aut.
Nawierzchnia i oznakowanie muszą przepuszczać wybrane IR albo zawierać okna;
zwykła pomalowana płyta nie jest z założenia przezroczysta. Otwory punktowe mogą
pozostawiać martwe pola i łatwo się brudzą. Mały prześwit utrudnia uzyskanie
wspólnego pola widzenia kilku detektorów — rozstaw wynika z próby optycznej.

Nie wystarczy jeden rząd detektorów: trzeba obserwować również odchylenie
poprzeczne, dwa znaczniki, łuki, rozjazdy i całą powierzchnię manewrów parkingowych.
Ilustracja skali, nie dobór rozstawu: trzy rzędy co 10 mm wzdłuż drogi to około
300 punktów na metr, 3000 na hipotetyczne 10 m; nie jest to policzona długość
TR-02 ani dowód dokładności. Ograniczenie do ulic i parkingów nie zapewnia
identyfikacji po odstawieniu poza nimi. Wymagania użytkownika nie zostały poluzowane.

Rzadkie punkty mogłyby wystarczyć do nadzoru ruchu przy dodatkowym prowadzeniu
mechanicznym albo lokalnym śledzeniu linii przez auto, ale byłaby to zmiana
obecnej koncepcji. Nie zakładamy zgody na tę zmianę. Przy obecnych wymaganiach
30 aut można obsługiwać pomiarowo w wielu modułach równolegle; problemem są
pokrycie, sąsiednie auta i opóźnienie całej pętli, nie tylko liczba adresów.

Proponowana następna próba po wyborze kierunku: odcinek jezdni 20–30 cm z jej
rzeczywistym materiałem, jeden samochód, granica modułów i drugi nadajnik obok.
Sprawdzić identyfikację na postoju, po przestawieniu i podczas jazdy, błąd XY/kąta,
martwe strefy, światło otoczenia oraz zabrudzenie. Bez implementacji i bez obietnicy
1–3 mm. Aktywne emitery nie identyfikują auta bez zasilania.

## 2026-12-12 — powrót do radia, podniesione i lokalne kotwice

Użytkownik chce wrócić do lokalizacji radiowej z ID auta i pomiarami względem
znanych odbiorników, dopuszczając także odwrotny kierunek transmisji. Makieta
prawdopodobnie drukowana 3D. Dopuszcza kotwice powyżej planszy na obwodzie oraz
dodatkowe przy drogach. To aktualizacja wcześniejszego ograniczenia montażu
czujników w planszy; nie oznacza zgody na kamery nad makietą.

Kandydat: UWB mierzące czas propagacji. Samo nadawanie ID ani RSSI zwykłego
radia nie dostarcza precyzyjnej odległości. Dwa sposoby do porównania:

- TWR: auto i kotwice wymieniają pakiety, uzyskując odległości; prostszy początek
  próby bez wspólnej precyzyjnej podstawy czasu wszystkich kotwic. Wyniki można
  przekazywać centrali; samochód nie musi sam wyznaczać współrzędnych.
- Uplink TDoA: auto nadaje pakiet ID, wiele kotwic znacznikuje czas odbioru.
  Centrala wykorzystuje różnice czasów (różnice odległości), nie bezpośrednio
  odległość do każdej kotwicy. Mniej wymian z autem, lecz kotwice wymagają
  precyzyjnej synchronizacji. Zwykła synchronizacja zegara Raspberry Pi nie wystarczy.

Źródło: [Qorvo, Getting Back to Basics with UWB](https://www.qorvo.com/-/media/files/qorvopublic/white-papers/qorvo-getting-back-to-basics-with-ultra-wideband-uwb-white-paper.pdf).

Ocena projektu: podniesienie kotwic może ograniczyć przesłonięcia; dodatkowe
kotwice z różnych kierunków mogą poprawić geometrię i umożliwić odrzucanie złych
odczytów. Nie należy po prostu uśredniać wszystkich odległości. Bliskość kotwicy
nie gwarantuje lepszej pozycji; liczą się kierunki, jakość sygnału i zasięg minimalny.
Potrzebne współrzędne XYZ anten, wysokość anteny auta i przeliczenie skośnej
odległości na model jezdni. Nie zakładać, że dowolnie duża wysokość pomaga XY.

Kalibracja obejmuje opóźnienia anten/urządzeń, współrzędne kotwic i powtarzalne
błędy. Osobno walidować punkty nieużyte do kalibracji, obroty auta, bliskość
innych aut i zmiany zabudowy. Wydruki bez przewodzących dodatków są korzystniejszym
punktem wyjścia niż metalowe budynki, ale nie usuwają odbić od stołu, baterii,
napędu i instalacji. Konkretny filament, farba i geometria wymagają próby.
Wpływ wielodrogowości i wysokości opisuje [Decawave APS006 v1.03](https://forum.qorvo.com/uploads/short-url/bVkGY18xEsijUq0OAm6iU64JeqF.pdf).

Nie zakładać 1–3 mm po dodaniu kotwic. [Qorvo DWM3001C](https://www.qorvo.com/products/p/DWM3001C)
podaje dokładność pozycji 2D <15 cm; to specyfikacja przykładu, nie limit fizyki
UWB ani przewidywany wynik Townloop. Błąd nawet 30 mm jest większy niż szerokość
auta 28 mm. Dopasowanie wyniku do osi ulicy nie stanowi pomiaru rzeczywistego
odchylenia od niej, zwłaszcza na rozjazdach i parkingach.

Pojedyncza antena nie daje orientacji stojącego auta. Dwa znaczniki oddalone
zaledwie o kilka centymetrów nie gwarantują użytecznego kąta przy centymetrowych
błędach lokalizacji. IMU/enkodery mogą pomagać w ruchu, ale nie zapewniają same
absolutnego kierunku po dowolnym ręcznym przestawieniu. Problem pozostaje otwarty.

Propozycja asystenta: docelowo zbadać układ 6–8 kotwic na obwodzie z regulowaną
wysokością, dodatkowe lokalne dopiero w zmierzonych słabych strefach. Pierwszy
test: 4 kotwice + 1 znacznik w docelowo złożonym aucie, potem porównanie do
większej liczby kotwic. Bez zakupu całej floty i bez deklaracji gabarytu modułu
w istniejącym aucie. Najpierw test nieruchomej planszy, narożników, obrotów,
zabudowy i wysokości kotwic; potem jazda, kilku sąsiadów i harmonogram 30 ID.
TWR i TDoA wymagają kontroli obciążenia/kolizji; 30 ID nie dowodzi 30 sprawnych
pętli prowadzenia. Auto po przestawieniu może być rozpoznane bez stanowiska
rejestracji, jeśli jest zasilane i ma dostateczną widoczność radiową.

Jeśli pomiary nie zamkną budżetu prowadzenia, konieczny dodatkowy pomiar/lokalne
utrzymywanie toru albo zmiana mechaniki/skali. Nie zatwierdzamy takiej zmiany
w imieniu użytkownika. Na tym etapie wybrano powrót do oceny radia, nie gotową
architekturę UWB, gwarancję precyzji czy implementację.

## 2026-12-12 — propozycja użytkownika: F/R nad dachem, 16 kotwic

Użytkownik proponuje dwa znaczniki na każde auto: `{uid}-front` i `{uid}-back`,
nieco powyżej dachu, oraz 16 kotwic: osiem na krawędziach planszy i osiem na
budynkach, sygnalizacji i latarniach. Zapisujemy jako wariant do weryfikacji,
nie potwierdzony projekt wykonawczy lub deklarację osiągniętej dokładności.
Nad dachem dopuszczono znaczniki radiowe; zakaz kamer nad makietą pozostaje.

Ocena: rozróżniona para F/R pozwala wyznaczyć kierunek na postoju bez jazdy
identyfikacyjnej. Znaczniki muszą mieć stałe pozycje względem podwozia, a nie
elastyczne maszty. Kalibrujemy pozycje anten w układzie auta i punkt sterowania
(np. środek tylnej osi); środek pary nie musi być tym punktem. Wspólne dopasowanie
sztywnego modelu auta do pomiarów jest lepszą propozycją niż dwa niezależne
filtry i bezwarunkowe odejmowanie ich pozycji. Odczyty F/R mają wspólny czas
odniesienia; niesynchroniczne próbki w ruchu wymagają kompensacji.

### Krótka baza a niepewność kąta — obliczenie ilustracyjne

Roboczo L=50 mm między centrami pomiarowymi anten, nie zatwierdzony gabaryt
modułów. Dla niezależnych, jednakowych błędów poprzecznych o odchyleniu σ:
`σ_kąta ≈ sqrt(2) × σ / L` w radianach (przybliżenie małych błędów).

| σ każdego punktu [mm] | Przybliżone σ kąta [°] |
| ---: | ---: |
| 1 | 1,62 |
| 3 | 4,86 |
| 5 | 8,10 |
| 10 | 16,21 |

To nie wyniki UWB ani błędy maksymalne. Dla dużego błędu przybliżenie słabnie.
Przy L=50 mm i celu σ kąta 1° potrzeba σ punktu około 0,62 mm w tym modelu.
Błędy wspólne obu punktów mogą częściowo znosić się w kącie, ale nadal przesuwają
całe auto; błędy zależne od anteny i kierunku nie muszą się znosić. Znany rozstaw
pomaga odrzucać złe wyniki, nie gwarantuje prawidłowej pozycji i kąta.
Zapas 3 mm mapy nadal obejmuje cały obrys, sterowanie i opóźnienie.

### Rozmieszczenie i gabaryt

Propozycja asystenta dla ośmiu kotwic zewnętrznych: cztery narożniki i cztery
środki boków. Osiem wewnętrznych rozłożyć na różnych kierunkach względem ulic,
z pokryciem rond, parkingów i środka mapy. Dokładne obiekty/XYZ wybrać po ocenie
geometrii i pomiarach. Nie ustalono zmian mapy. Kotwice muszą być sztywno
zamocowane; przestawienie budynku lub ugięcie latarni zmienia kalibrację.
Znane XYZ i wysokość anten auta; zasilanie i transmisja kotwic przewodowe są
propozycją. Synchronizacja TDoA wymaga osobnego rozwiązania sprzętowego/radiowego;
sam przewód danych lub zwykły Ethernet jej nie gwarantuje.

Wyniesienie anten może poprawić widoczność i odsunąć je od baterii/napędu.
Nie oznacza, że cała elektronika przestaje zajmować miejsce: pozostają zasilanie,
połączenia i strefy wolne wokół anten. Cały DWM3001C ma 27 × 19,13 × 3,2 mm;
dwa takie moduły nie są dwiema drobnymi antenkami. To przykład gabarytu,
nie wybór części. Źródło: [Qorvo DWM3001C](https://www.qorvo.com/products/p/DWM3001C).
Własna konstrukcja z antenami zewnętrznymi wymaga doboru RF; przeniesienie
samej anteny na przewodzie nie jest dowolną modyfikacją gotowego modułu.
Wysokość auta wzrośnie ponad dotychczasowe 25 mm — do przyszłej kontroli kolizji.

### 60 znaczników i obciążenie

30 aut daje 60 logicznych znaczników. Każdy ma niepowtarzalny adres radiowy,
a rejestr wiąże go z UID auta, rolą F/R i sesją. Nazwa tekstowa nie zastępuje
unikalności i kontroli restartu/duplikatów. Nie wolno mieszać próbek różnych sesji.
Utrata jednego znacznika oznacza utratę pełnego świeżego pomiaru orientacji;
bez potwierdzonego trybu awaryjnego blokować ruch i ponawiać akwizycję.

Pełny TWR 60 × 16 = 960 pomiarów par na ramkę; przy przykładowych 20 Hz
19 200 pomiarów par/s, każdy z wymianą pakietów. To rachunek obciążenia,
nie zmierzona przepustowość ani stwierdzenie niemożliwości wszystkich protokołów.
W uplink TDoA pojedynczy pakiet może odbierać wiele kotwic jednocześnie:
60 × 20 Hz = 1200 pakietów znaczników/s przed narzutem i synchronizacją.
Dobór PHY, długości pakietu, przerw, kolizji i opóźnień musi potwierdzić taki cel.
Proponowane TDoA dla pełnej konfiguracji; TWR z wybranymi kotwicami do wczesnej próby.
Nie mnożyć emisji TDoA przez 16, choć rośnie liczba odczytów i strumień do centrali.

16 kotwic daje redundancję i potencjalnie lepszą geometrię. Nie zapewnia
16-krotnie lepszej dokładności ani usunięcia błędów systematycznych. Wybierać
lub ważyć odczyty według jakości i geometrii; nie tylko według odległości.

Następny krok proponowany: jeden samochód z dwoma sztywnymi znacznikami,
porównanie 4/8/16 kotwic na tych samych punktach, oddzielne metryki pozycji i kąta,
obroty na postoju i jazda, potem kilka aut oraz obciążenie 60 znaczników.
Wymagany test złożonego auta i zabudowanej planszy. Nadal brak potwierdzenia
1–3 mm, pinoutu, BOM, poboru mocy, gabarytów nowych znaczników i firmware.
