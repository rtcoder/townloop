# Rejestr decyzji

## 2026-12-08 — wymagania użytkownika

- Nazwa repozytorium: `townloop`, utworzone i podpięte do rozmowy.
- Najpierw wersja cyfrowa; później makieta około 1 × 1 m ze wspólnym rdzeniem.
- 20–30 aut to cała flota, nie liczba pojazdów jednocześnie w ruchu.
- Agent może samodzielnie commitować i pushować; każda zakończona zmiana
  ma zostać zachowana w Git.
- Istotne ustalenia muszą być zapisywane w repozytorium i dostępne z `AGENTS.md`.
- Pages: publikacja po pushu do `main`; użytkownik ustawił źródło GitHub Actions.
- Releases: tworzone po pushu tagu; docelowo aplikacja, firmware, dane makiety,
  druk 3D, schematy i pełna instrukcja uruchomienia w jednej dystrybucji.
- Katalogi nowych dziedzin tworzymy dopiero, gdy są potrzebne.

## 2026-12-08 — wybory organizacyjne asystenta w ramach zlecenia

- `docs/` przechowuje pamięć projektu, `site/` pliki publikowane przez Pages.
- `AGENTS.md` używa standardowej nazwy wielkimi literami.
- Testy i pakowanie infrastruktury używają Python 3 ze standardową biblioteką;
  nie przesądza to języka przyszłej aplikacji ani firmware'u.
- Wczesne tagi tworzą prerelease z jawną listą braków. Dopiero kompletna,
  sprawdzona dystrybucja może być wydaniem stabilnym.
- Prerelease nie zastępuje wymogu kompletności docelowego produktu.

## 2026-12-09 — skille projektowe na zlecenie użytkownika

- Utworzyć `townloop-simulation`, `townloop-hardware`, `townloop-fabrication`
  i `townloop-release` w `.agents/skills/`, zapisać commit i push.
- Po przygotowaniu skilli wracamy do planowania miasta; to zlecenie nie obejmuje
  rozpoczęcia implementacji symulatora ani wyboru technologii.
- Wybór organizacyjny asystenta: krótkie, samodzielne instrukcje z odnośnikami
  do istniejącej dokumentacji, bez dodatkowych pluginów, pustych szablonów
  i powielania narzędzi pakowania. Utrzymać katalog skilli w `docs/SKILLS.md`.

## 2026-12-09 — mapa przed programem

- Użytkownik zlecił pierwszy prosty rzut miasta w PNG/JPG do wspólnego poprawiania.
- Rozmieszczenie elementów w późniejszej aplikacji i fizycznej makiecie ma być takie
  samo. Po uzgodnieniu mapy potrzebne będzie jedno źródło geometrii i identyfikatorów
  elementów dla obu wersji; sam obraz koncepcyjny jeszcze nim nie jest.
- Dopiero po dopracowaniu mapy tworzymy program; platforma web/desktop pozostaje
  otwarta, aplikacja mobilna jest celem późniejszym.
- Wariant 01 asystenta: obwodowa pętla z dwoma łącznikami przez środek, sześć domów,
  warsztat, sklep, szpital i policja. Centralne skrzyżowanie z sygnalizacją,
  pozostałe włączenia z oznaczonym pierwszeństwem. To propozycja, nie zatwierdzony plan.

## 2026-12-09 — dojazdy w wariancie 02

- Użytkownik ocenił ogólny układ wariantu 01 jako sensowny i zlecił dopracowanie
  dojazdów do wszystkich domów i parkingów, aby samochody mogły wyjeżdżać na ulice.
- Nadal wyłącznie mapa, bez programowania. Zachować poprzednią wersję obrazu.
- Proponowany podział: cztery górne domy z podjazdami do północnej obwodowej,
  dwa dolne domy do poziomego łącznika; wspólny plac warsztatu i sklepu z wyjazdem
  na południe oraz połączone parkingi szpitala i policji z wyjazdem na wschód.
- Czytelne połączenie na rzucie nie jest jeszcze potwierdzeniem promieni skrętu
  i szerokości dla docelowych samochodzików.

## 2026-12-09 — pojemność i manewry w wariancie 03

- Użytkownik zlecił sprawdzenie miejsc dla całej floty 20–30 aut i dopracowanie
  przestrzeni manewrowej. Nadal wyłącznie mapa, bez programowania.
- Propozycja asystenta: 34 ponumerowane miejsca — po 2 przy każdym domu (12),
  12 przy warsztacie/sklepie, 6 przy szpitalu, 4 przy policji.
- W tej sumie są 4 miejsca służbowe (29, 30, 33, 34); pozostałe 30 jest ogólnych.
  Nie ustalono liczby pojazdów służbowych ani nie zwiększono floty.
- Duże parkingi mają otrzymać osobne wjazdy i wyjazdy oraz wolne alejki między
  rzędami; przy domach dwa niezależne stanowiska i plac manewrowy zamiast parkowania
  w szeregu. Zmniejszenie części zieleni i lokalne korekty budynków służą uzyskaniu miejsca.
- Pojemność całego miasta nie gwarantuje wolnego miejsca pod każdym celem podróży.
  Potwierdzenie fizycznych manewrów wymaga później gabarytów i promienia skrętu aut.

## 2026-12-09 — robocze wymiary i geometria wariantu 04

- Użytkownik zlecił ustalenie roboczych wymiarów samochodzików i sprawdzenie dróg,
  parkingów oraz zakrętów na makiecie 1 × 1 m. Nadal wyłącznie mapa, bez programu.
- Propozycja asystenta: auto 45 × 22 mm, rozstaw osi 27 mm, zwisy po 9 mm,
  minimalny promień toru tylnej osi R55, obrys ruchu z marginesem 3 mm.
- Jezdnia 90 mm, stanowisko 60 × 36 mm, alejka 100 mm; nadal 34 stanowiska.
  Dwa parkingi osiedlowe po 6 miejsc zastępują osobne place przy domach.
  Parking służb otrzymuje wjazd od północy i wyjazd na południe, jak pozostałe.
- Narożniki obwodowej: promień osi 110 mm, tory pojazdów R87,5 / R132,5.
  Lewe skręty na zewnętrznych skrzyżowaniach T: R100, ponieważ ciasny R55
  naruszał przyjęty margines krawędzi. Centralne skręty i prawe włączenia: R55.
- 34 kontrole postojowe i 135 kontroli torów z powiększonym obrysem dały wynik
  dodatni. To numeryczna geometria przy zadanych warunkach, nie sprawdzony sprzęt
  ani dowód bezkolizyjności dowolnego jednoczesnego ruchu.
- Układ wymaga cofania, możliwości ustawienia skrętu podczas zatrzymania
  i rozdzielenia manewrów w jednej alejce. Po prototypie powtórzyć kontrolę
  dla zmierzonych wymiarów, promienia i błędu prowadzenia.
- Zachować warianty 01–03. Nowy rzut techniczny, obwiednie, parametry i wyniki
  zapisano w `layouts/concepts/v04/`; bez kodu aplikacji i wyboru elektroniki.

## 2026-12-09 — przegląd wykonalności samochodu przed zatwierdzeniem wymiarów

- Użytkownik zlecił sprawdzenie upakowania napędu, skrętu, zasilania i sterowania
  w 45 × 22 mm oraz porównanie z prowadzeniem pod makietą; nadal bez programowania.
- Analiza katalogowa nie potwierdza kompletnego zestawu. Mały MCU/radio i mostek H
  są dostępne, lecz pozostają skręt, przekładnia do osi, wysokość, połączenia i ogniwo.
  TinyCircuits 70 mAh o limicie 70 mA odpada dla badanego napędu i serwa;
  wstępny bilans jednoczesnego rozruchu/blokady wynosi około 560 mA.
- Rekomendacja asystenta, nie decyzja użytkownika: własny napęd i aktywny skręt
  w autach, centralne planowanie i zewnętrzna lokalizacja. Rozważyć większy obrys
  60 × 28 × 25 mm do próby montażowej, bez automatycznego zatwierdzania tego wymiaru.
- Porównano też napęd własny z prowadzeniem drutem, wspólny łańcuch magnetyczny
  i niezależne wózki/głowice pod płytą. Wspólny łańcuch ogranicza niezależność;
  niezależne głowice przenoszą złożoność do infrastruktury pod makietą.
- Wariant 04 pozostaje bez zmian geometrii i bez zatwierdzenia produkcyjnego.
  Najpierw montaż jednego podwozia, dobór prądowy ogniwa i pomiary; potem ponowna
  kontrola mapy. Nie zamawiano części, nie projektowano PCB ani firmware.
- Źródła, ograniczenia i procedurę następnej próby zapisano w
  `docs/research/2026-12-09-vehicle-feasibility.md` wraz z porównaniem obrysów części.

## 2026-12-09 — napęd i skręt w aucie, obrys montażowy 60 mm

- Decyzja użytkownika: napęd i aktywny skręt w każdym aucie. Przygotować układ
  części dla 60 × 28 × 25 mm i sprawdzić odpowiedni akumulator; bez programowania
  i bez zmiany mapy.
- Propozycja asystenta: warstwy napęd / własna PCB / wyjmowany akumulator;
  serwo z przodu, silnik wzdłużny i rezerwa na przekładnię przy tylnej osi.
- Kandydat na ogniwo E-flite EFLB1501S25: 150 mAh 1S, nominalnie
  37,5 × 12,2 × 5,5 mm, deklarowane 3,75 A ciągle. Prądowo odpowiada
  szacowanemu szczytowi 0,56 A; tolerancje i pasujące złącze wymagają pomiaru.
- Układ i części nie są zatwierdzonym projektem produkcyjnym. Nie dobrano jeszcze
  kompletnej przekładni kątowej, zwrotnic, mocowań ani własnej PCB.
- Koła Ø10 × 2,5, rozstaw osi 32 i kół 18 mm to propozycje do próby.
  R55 jest celem geometrycznym, nie zmierzonym promieniem tego samochodu.
- Rzuty i raport: `docs/research/vehicle-60-v01/`. To dokumentacja koncepcyjna;
  komponenty sprzętowe wydania pozostają `planned`. Nie zamawiano części.
- Mapa v04 zachowuje poprzednie parametry. Auto 60 mm zajmuje pełną długość
  stanowiska 60 mm; później konieczna ponowna kontrola parkowania i manewrów.

## 2026-12-09 — dopracowanie przekładni i skrętu w obrysie 60 mm

- Użytkownik zlecił konkretny dobór części i kontrolę sensownych luzów
  w 60 × 28 × 25 mm, nadal bez programowania i bez zmiany mapy.
- Propozycja asystenta v02: SOL-EXPERT G90M zamiast Pololu 2359 z dodatkową
  przekładnią kątową; przednia oś 31153, tylne koła 31155, koła Ø8,5 i rozstaw
  16,5. Zachowane serwo PA030120-01 i akumulator EFLB1501S25.
- G90M zawiera gotowe zazębienie i łożyskowanie osi. Długość katalogowa około
  15 mm nie obejmuje silnika; przyjęto konserwatywnie 31,2 mm bez przewodów.
- Tylne koła sztywno połączone, bez dyferencjału: jawna zmiana względem sugestii
  jednego koła swobodnego z v01. Sprawdzić tarcie i powtarzalność toru.
- Osie roboczo X=17,5 i X=52; elektronika Z=12…15, ogniwo Z=17…22,5.
  Pozycja tylnej osi względem obudowy wymaga potwierdzenia na egzemplarzu.
- Sprawdzono obwiednie opon przy ±40° i zakresie położeń sworzni. Wybrane luzy
  po wspólnym budżecie błędu 0,3 mm wynoszą około 1,2–1,3 mm. To nie dowód
  osiągania ±40° ani kompletnej kinematyki fabrycznej osi i popychacza.
- G90M: limit karty 4,0 V, dlatego pełne 4,2 V LiPo nie jest zatwierdzone.
  Propozycja szyny silnika 3,0 V; orientacyjny szczyt gałęzi około 0,78 A.
- Dobór i rysunek zapisano w `docs/research/vehicle-60-v02/`. Pozostają do
  pomiaru uszy/orczyk serwa, drążek, zaczepy i tolerancje zmontowanego napędu.
  Brak testu fizycznego, CAD, PCB i plików produkcyjnych; komponenty wydania
  nadal `planned`. Zachowano v01 i mapę v04.

## 2026-12-12 — druga, niezależna makieta z siatką ulic

- Użytkownik zlecił dodatkową mapę inspirowaną skrzyżowaniami NYC. Ma istnieć
  obok pierwszej, nie zamiast niej. Rozmiar może być większy, dobór pozostawił
  asystentowi. Cel: wiele tras A–B, ruch jednokierunkowy, światła w kilku
  miejscach, pierwszeństwo, STOP i wloty do ulic; objazd może być dłuższy i szybszy.
- Propozycja asystenta MG-01: 1800 × 1800 mm, 16 kwartałów i 25 węzłów
  (21 skrzyżowań, 4 narożniki). 8 sygnalizacji, 6 skrzyżowań ze STOP na kończącym
  się wlocie, 7 z pierwszeństwem; dwukierunkowa obwodnica, środek jednokierunkowy.
- Zachować niską zabudowę i flotę 20–30 aut; sześć parkingów po sześć miejsc.
  Wymiary robocze: jezdnie 70/110 mm, stanowiska 72 × 40, alejki 110 mm,
  odstępy osi ulic 360 mm, rezerwy węzłów 140 × 140. Nie zatwierdzać jeszcze
  fizycznych łuków ani manewrów auta 60 × 28 mm.
- Umowny odcinek 250 m nie ustala skali modelarskiej. Przykład A2–E2:
  najkrótsza 1 km / 2:28 bez korka i 5:28 z dodatkowym zatorem 180 s;
  objazd południowy 1,5 km / 3:00, alternatywa północna 2 km / 4:28.
- Sprawdzono skierowany graf 25 węzłów i 56 krawędzi oraz trasy przy zamknięciu
  odcinka. Brak działającego symulatora, faz świateł, torów i testów fizycznych.
- Osobny katalog `layouts/concepts/manhattan-grid/v01/`; stare warianty bez zmian.
  Wydanie nadal nie ma gotowego komponentu mapy wykonywalnej (`planned`).

## 2026-12-12 — trzecia mapa: uproszczony Piotrków Trybunalski

- Użytkownik poprosił o dodatkową mapę Piotrkowa, dopuszczając uproszczenie,
  i przekazał zrzut okolicy Ronda Sulejowskiego. Zachować obie wcześniejsze mapy.
- Propozycja asystenta PT-01: 2000 × 1600 mm, trzy ronda, główne ulice i Strawa,
  schematyczne Zamek Królewski oraz Mediateka; bez jednej skali geograficznej.
- Parkingi P1–P3 po 12 miejsc, trzy lokalizacje sygnalizacji, dwukierunkowość
  ulic i wymiary to nasze dodatki do scenariusza, nie potwierdzone dane miejskie.
  Flota nadal 20–30 aut. Jezdnie 110/90 mm, stanowiska 40 × 72, alejki 110 mm.
- Trzy warianty A–B: przez Rondo Sulejowskie, Bugajską lub Garbarską.
  Bez deklaracji rzeczywistych kilometrów/czasów i bez rankingu najkrótszej trasy.
- Graf 20 węzłów / 23 odcinków jest spójny. Parkingi mieszczą się poza jezdniami
  i rzeką. Nie sprawdzono torów skrętu, parkowania, fizycznych nawrotów ani
  bieżącej organizacji ruchu w Piotrkowie. Ucięte ulice to zamknięte granice modelu.
- Materiały w `layouts/concepts/piotrkow/v01/`: PNG/SVG planu i tras, opis,
  dane koncepcyjne. Wydanie nadal nie zawiera gotowej mapy wykonywalnej.

## 2026-12-12 — synteza doświadczeń: miasteczko TR-01, etap dróg

- Użytkownik zlecił mocniejszą mapę miasteczka z nieregularnymi ulicami,
  skrzyżowaniami, rondami, światłami, pierwszeństwem i drogami jednokierunkowymi.
  Teraz wyłącznie drogi; zostawić miejsce na osiedla, obiekty publiczne i parkingi.
- Propozycja asystenta TR-01: 2400 × 1800 mm, 3 ronda, 5 skrzyżowań ze światłami,
  3 z pierwszeństwem (4 wloty STOP), 4 ulice jednokierunkowe. Jezdnie 110/100/70 mm.
  To wymiary robocze, nie zatwierdzona specyfikacja makiety ani sprawdzony tor auta.
- Łagodne krzywe i różne kąty wlotów zastępują regularną siatkę. Sieć zamknięta
  na płycie, bez terminali; trzy odrębne korytarze R1–R2 dają objazdy.
- Sprawdzono graf 15 węzłów / 24 odcinków: wszystkie 225 par osiągalne,
  również po każdym pojedynczym zamknięciu odcinka. Nie ma przypadkowych przecięć
  osi. Sprawdzono obrys płyty, wolne obszary i próbki krzywizny odcinków.
- 10 obszarów rezerwy, łącznie około 1,13 m² wnętrza po odjęciu rezerw dróg.
  Trzy mieszczą prostokąt co najmniej 240 × 254 mm; nie oznacza to gotowych
  parkingów. Dojazdy, manewry i postój całej floty 20–30 aut do zaprojektowania.
- Starszych map nie zmieniono. Materiały w `layouts/concepts/town-roads/v01/`.
  Nadal bez aplikacji, firmware, zabudowy i mapy wykonywalnej w wydaniu.

## 2026-12-12 — pisemna propozycja zabudowy TR-01

- Użytkownik poprosił na razie o pisemną propozycję obiektów; nie zlecił
  ich nanoszenia na mapę. Rysunki, geometria i dane TR-01 pozostają bez zmian.
- Propozycja asystenta: dwa osiedla, zakład pracy, urząd z biblioteką, pawilon
  usługowy, komisariat, mały szpital z przychodnią i zieleń. Razem 13 brył.
- Z04 pozostawić jako rezerwę; remiza albo przedszkole są opcjami na później.
- Cel 40 miejsc oraz skład 28 aut cywilnych + radiowóz + karetka dla wariantu
  30 aut są propozycjami, nie zatwierdzonymi wymaganiami ani wynikiem pomiarów.
  Bilans nocny zakłada publiczny parking centrum dostępny dla mieszkańców.
- Szczegóły: `docs/plans/2026-12-12-town-buildings-proposal.md`. Dopiero po
  wyborze programu sprawdzić wspólne rozmieszczenie brył, dojazdów i parkingów.

## 2026-12-12 — TR-02: zabudowa i sprawdzone manewry parkingowe

- Źródło: użytkownik zaakceptował propozycję obiektów i polecił nanieść budynki
  oraz parkingi, sprawdzając miejsce, wjazdy, wyjazdy i manewry; nadal bez programu.
- Po zgłoszeniu ciasnoty 2400 × 1800 mm użytkownik jawnie wybrał **robocze
  2800 × 2100 mm z zachowaniem pełnych 13 budynków i 40 miejsc**.
- Propozycja rozmieszczenia TR-02: 7 budynków mieszkalnych, 2 pracy, 2 centrum,
  komisariat i szpital. P1–P6: 12 + 8 + 8 + 6 + 4 + 2 stanowiska.
  Z04 pozostaje rezerwą. 38 miejsc ogólnych/mieszkańców + karetka 35 i radiowóz 39.
- Osie dróg i ich punkty kontrolne powiększono 7/6; szerokości 110/100/70 mm
  pozostają. Topologia i kierunki TR-01 bez zmian. Starszych map nie zmieniono.
- Parametry propozycji: auto 60 × 28 mm, R70 tylnej osi, margines 3 mm na każdym
  aucie; stanowiska 76 × 44 mm i alejki 140 mm. Wszystkie 80 pełnych manewrów
  przeszło przy zajętych pozostałych 39 miejscach. Dodatkowy odstęp od
  powiększonego sąsiedniego auta minimum 7,717 mm, od budynku 22,949 mm.
- Sześć osobnych wjazdów i wyjazdów; 12 obwiedni dojazdowych mieści się na
  właściwych pasach ulic. Cofanie na miejsce, wyjazd przodem. Jeden ruchomy
  pojazd na parking i jego dojazdy, rezerwacja miejsca i konfliktów na ulicy.
- Wariant 28 aut cywilnych + 2 służbowe może nocować: 20 osiedlowych + 8 centrum
  + 2 służbowe. To przykład przydziału, nie zatwierdzony skład floty.
- Karetka i radiowóz mają własne stanowiska, ale wspólne dojazdy swoich parkingów;
  brak niezależnego pasa awaryjnego. To ograniczenie względem wcześniejszego
  pomysłu osobnego podjazdu karetki. Priorytet służb wymaga przyszłego sterowania.
- Nie zatwierdza to fizycznego R70, tolerancji prowadzenia, skrętów w całym
  mieście, faz świateł ani równoczesnego ruchu. Chodniki i wyposażenie do dodania.
- Materiały: `layouts/concepts/town-roads/v02/`. JSON to statyczna dokumentacja,
  nie działający symulator. Komponent mapy wykonywalnej nadal `planned`.

## 2026-12-12 — centralne sterowanie, ID i czujniki w planszy

- Źródło: użytkownik polecił opracować komunikację; auto ma przyjmować i wykonywać
  polecenia, plansza znać położenie każdego auta i zarządzać ruchem. Każde auto
  ma unikalne ID. Nie zlecono implementacji programu.
- Doprecyzowanie użytkownika: czujniki w planszy; odrzucono kamery nad makietą
  ze znacznikami na dachach. Następnie odrzucono obowiązkowe stanowisko rejestracji
  po ręcznym przestawieniu lub utracie śladu: ID ma być rozpoznawane automatycznie
  w dowolnym miejscu. To wymagania, nie deklaracja osiągniętej wykonalności.
- Z tego powodu pasywne magnesy i przypisywanie ID wyłącznie przez ciągłość śladu
  nie wystarczają. RFID/NFC tylko w punktach nie zapewnia pełnej pozycji i orientacji.
- Propozycja asystenta do próby: kodowane emitery IR przód/tył pod autem,
  analogowa matryca fotodetektorów w planszy i nawierzchnia przepuszczająca IR.
  Alternatywa: aktywny znacznik magnetyczny/indukcyjny; cewki i ich gabaryty do badań.
  Żadnego wariantu pomiaru ani materiału nawierzchni użytkownik jeszcze nie wybrał.
- Propozycja łączności: BLE, dwie bramki centralne po 15 aut, kandydat ANNA-B112
  w samochodzie. Bez gwarancji wydajności, gotowego firmware, pinoutu i BOM.
- Auto pozostaje wykonawcą: potwierdzenia, telemetria i lokalny watchdog są
  proponowaną warstwą wykonania; trasy i pętla pozycji należą do planszy.
- Nie utożsamiać ACK, adresu radiowego ani pozycji zadanej z fizycznym pomiarem.
  Aktywny znacznik bez zasilania nie zapewnia odczytu ID; pomiar niepewny blokuje ruch.
- Analiza i ograniczenia: `docs/research/2026-12-12-vehicle-board-communication.md`.
  Wymagany test próbki, kilku aut i docelowego obciążenia, zanim zatwierdzimy
  dokładność, rozstaw czujników, pełne pokrycie oraz zakupy całej floty.

## 2026-12-12 — propozycja ośmiu kotwic lokalizacyjnych

- Źródło: użytkownik zaproponował pomiar odległości auta od ośmiu czujników
  na obwodzie: narożniki i środki boków. To wariant do oceny, nie zatwierdzony wybór.
- Analiza: multilateracja umożliwia obliczenie pozycji; osiem punktów poprawia
  nadmiarowość, ale nie gwarantuje błędu 3 mm. UWB z ID jest kandydatem do pomiarów,
  a parametry przykładowego DWM3001C (<15 cm 2D) nie potwierdzają potrzebnej precyzji.
- Nadal wymagany osobny pomiar orientacji na postoju, walidacja przesłonięć,
  opóźnień, wydajności dla 30 aut oraz gabarytu i zasilania znacznika.
- Porównanie i źródła dopisano do analizy komunikacji. Brak zmian mapy, kodu,
  wyboru czujników i deklaracji, że wcześniejsze IR lub magnetyka są sprawdzone.

## 2026-12-12 — porównanie metod lokalizacji

- Użytkownik poprosił o różne opcje lokalizacji; nie wybrał jeszcze technologii.
- Porównano sześć rodzin: UWB, ultradźwięki, kodowane IR z fotodetektorami/PSD,
  kamery od spodu, aktywne EM oraz hybrydę pomiaru zgrubnego i dokładnego.
- Kamery pod powierzchnią są jedynie nową opcją do oceny; nie zakładać ich akceptacji
  ani wracać do odrzuconych kamer nad makietą. Optyka wymaga transmisji przez jezdnię.
- Rekomendacje asystenta są warunkowe względem materiału nawierzchni i akceptacji
  kamer wewnętrznych. Profesjonalne systemy EM nie dowodzą wykonalności własnych cewek;
  rozdzielczość PSD nie jest dokładnością lokalizacji na całej płycie.
- Dokument: `docs/research/2026-12-12-localization-options.md`. Bez implementacji,
  wyboru części, zmian mapy i obietnicy zmierzonej precyzji. Najpierw próba fragmentu.

## 2026-12-12 — rozwinięcie wariantu magnetycznego ML-01

- Źródło: użytkownik zlecił sprawdzenie części, gabarytu i celu 1–3 mm dla 30 aut,
  bez programowania. Nie oznacza to zatwierdzenia technologii ani zakupu floty.
- Analiza: aktywne cewki F/R z identyfikacją powiązaną z radiem; odbiorniki
  indukcyjne lokalnie w planszy. Osiem odbiorników na obwodzie nie jest zalecaną
  architekturą dla małych cewek i tej dokładności. Wyłączone auto pozostaje niewidoczne.
- Propozycje: Coilcraft 1812LS-105XJRC, DRV8210DSGR, dwie boczne PCB 32 × 4,6 mm.
  Minimalny policzony luz po budżecie 0,3 mm to 0,45 mm; pełny montaż niepotwierdzony.
  Zewnętrzne pole 1812LS wymaga pomiaru — katalogowa indukcyjność go nie gwarantuje.
- Dokładność 1–3 mm dla 30 aut niepotwierdzona. Publikacja dla sześciu nadajników
  osiąga medianę 3,1 mm, ale P95 7,1 mm; nie przenosić wyniku na nasz zestaw.
  Zapas 3 mm w geometrii mapy dotyczy całego obrysu, nie wyłącznie pomiaru XY.
- Materiały: `docs/research/magnetic-localization-v01/`. Następny krok proponowany:
  tor TX/RX, próbka ośmiu odbiorników i jedno auto, następnie trzy i obciążenie 30.
  Nie dodano kodu, schematu wykonawczego, nowych komponentów wydania ani zmian mapy.

## 2026-12-12 — odrzucenie ML-01, ocena czujników w jezdni

- Źródło: użytkownikowi nie odpowiada wariant magnetyczny; poprosił o ocenę
  złożoności czujników w drodze. ML-01 zachowujemy jako analizę historyczną.
- To nie zatwierdza IR ani ograniczenia pokrycia do punktów. Nadal wymagane ID
  po ręcznym przestawieniu, pomiar z planszy i centralne sterowanie.
- Propozycja asystenta: moduły optyczne w drodze + dwa kodowane emitery IR pod autem.
  Punktowy czujnik obecności nie zastępuje odczytu ID ani ciągłego pomiaru XY/kąta.
- Dopisano ocenę w `docs/research/2026-12-12-localization-options.md`; rozstaw,
  koszt i 1–3 mm wymagają prób. Bez kodu, zakupów i zmian mapy.

## 2026-12-12 — powrót do radia i rozszerzenie miejsc montażu kotwic

- Źródło: użytkownik chce wrócić do radia z ID i odległościami; dopuszcza kotwice
  wyżej na obwodzie i dodatkowe blisko dróg. Makieta prawdopodobnie drukowana 3D.
- Dopuszczenie kotwic radiowych nad poziomem płyty aktualizuje wcześniejszy wymóg
  czujników w planszy. Nie zmienia odrzucenia kamer nad makietą.
- Propozycja asystenta: UWB, próba TWR 4 kotwice + 1 znacznik, porównanie do
  6–8 kotwic i lokalnych uzupełnień. TDoA to alternatywa z synchronizacją kotwic.
- Kalibracja i większa liczba kotwic nie zatwierdzają 1–3 mm ani pomiaru kierunku
  na postoju. Nadal bez wyboru modułu, zakupów, kodu i zmian mapy.
- Analiza w `docs/research/2026-12-12-localization-options.md`.

## 2026-12-12 — dwa znaczniki nad dachem i 16 kotwic

- Źródło: propozycja użytkownika: `{uid}-front` i `{uid}-back` na każdym aucie,
  nieco nad dachem; osiem kotwic na krawędziach oraz osiem na budynkach,
  sygnalizacji i latarniach. Nie wybiera to modułu ani nie potwierdza dokładności.
- Para rozstrzyga sposób pomiaru orientacji na postoju, ale krótka baza jest
  ograniczeniem precyzji. Robocze 50 mm nie jest zatwierdzonym wymiarem montażu.
- 30 aut = 60 znaczników. Asystent proponuje ocenę TDoA i wspólnego modelu
  sztywnego auta; 16 kotwic nie daje automatycznie milimetrów. Kontrola gabarytów,
  zasilania, synchronizacji, kalibracji i opóźnień pozostaje do wykonania.
- Analiza w `docs/research/2026-12-12-localization-options.md`; bez kodu,
  zakupów i zmian mapy. Brak zgody na kamery nad makietą.

## 2026-12-12 — ponowne rozważenie kamer nad makietą

- Źródło: użytkownik poprosił o opis wcześniej odrzuconego wariantu z kamerą.
  To zlecenie analizy, nie zatwierdzenie montażu ani zastąpienia UWB.
- Opisano pasywne znaczniki AprilTag/ArUco, pozycję i orientację z jednego kodu,
  optykę, kalibrację wysokości dachu, widoczność, opóźnienia oraz obciążenie 30 aut.
- Propozycja asystenta: jedna kamera do próby; porównać pełny kadr z kilkoma
  mniejszymi polami. Przykład czterech kamer 4K nie jest gotowym BOM ani dowodem
  dokładności 1–3 mm. Zakrytego znacznika nie da się wiarygodnie odczytać.
- Dokument: `docs/research/2026-12-12-overhead-camera-localization.md`.
  Bez kodu, zakupów i zmian mapy. Poprzedni wariant UWB pozostaje udokumentowany.

## 2026-12-13 — przegląd narzędzi do dokładnej lokalizacji kamerami

- Użytkownik zlecił wyszukanie w internecie narzędzi dających najlepszą dokładność;
  w kontekście ostatniej rozmowy zbadano kamery, optykę i oprogramowanie śledzenia.
- Gotowe systemy: OptiTrack PrimeX 41/Motive i Vicon; kandydat własny: Basler
  a2A4096-30umPRO, Kowa LM12FC24M, AprilTag 3 i OpenCV/ChArUco. To rekomendacje
  asystenta do oceny, nie wybór użytkownika. Nie porównywać różnych metryk błędu
  jako identycznych i nie uznawać mm/piksel za dokładność systemu.
- Cena katalogowa czterech par Basler/Kowa wynosi 8528 EUR netto bez reszty systemu;
  gotowe systemy wymagają wyceny. Żadna oferta nie potwierdza jeszcze całego zadania
  z 30 autami, ich ID, orientacją i zapasem prowadzenia. Nie wykonano zakupów,
  kontaktu z dostawcami, implementacji ani zmian mapy.
- Dokument: `docs/research/2026-12-13-optical-tracking-tools.md`.

## 2026-12-13 — przegląd lokalizacji bez kamer, priorytet dokładności

- Źródło: użytkownik poprosił o wyszukanie różnych czujników bez kamer, skupiając
  się na dokładności. To zlecenie analizy, nie zatwierdzenie konkretnego systemu.
- Porównano VIPER/LATUS, Lighthouse, Hawkeye, Hamamatsu PSD, UWB, Marvelmind,
  interferometr i XPlanar. Oddzielono błąd pozycji od odległości, jittera,
  powtarzalności i rozdzielczości. Nie znaleziono potwierdzenia pełnego zadania
  30 aut 60 × 28 × 25 mm z dokładnością 1–3 mm bez kamer.
- Propozycja asystenta: Lighthouse do próby, jeśli dopuszczone zostaną czujniki
  w aucie; PSD/Hawkeye jako kierunki badawcze przy nieruchomych odbiornikach.
  Nie przywrócono odrzuconego ML-01 ani nie zatwierdzono zmiany architektury.
- Dokument: `docs/research/2026-12-13-camera-free-precision-localization.md`.
  Bez kodu, zakupów, kontaktu z dostawcami i zmian mapy.

## 2026-12-13 — czujniki na autach, odrzucenie Lighthouse i budżet 1000 PLN

- Użytkownik dopuścił czujniki na autach podczas rozwijania Lighthouse.
  Centralne planowanie i unikalne ID pozostają wymaganiami.
- Następnie odrzucił Lighthouse ze względu na koszt i ustalił budżet 1000 PLN
  na lokalizację całych 30 aut, bez napędu, akumulatorów i makiety.
- Nie zatwierdzono powrotu do kamer ani innej technologii. Kamera z nadrukami
  pozostaje propozycją asystenta do oceny w nowym budżecie.
- Na prośbę użytkownika obliczono robocze prędkości: parking 10–15 mm/s,
  łuki 20–30 mm/s, ulice 40 mm/s, warunkowo proste 60 mm/s. To propozycje,
  a nie zmierzone limity; pierwsze próby 20 mm/s. Niepewność lokalizacji i droga
  hamowania nadal wymagają pomiaru; mniejsza prędkość nie usuwa stałego błędu XY.
- Wyniki: `docs/research/2026-12-13-localization-budget-and-speeds.md`.
  Bez kodu, zakupów i zmian mapy.

## 2026-12-13 — ocena propozycji kamerowej z załączonej rozmowy

- Użytkownik poprosił o opinię; wypowiedzi osób na zrzucie nie są przyjętymi
  wymaganiami. Nie zatwierdzono kamery, grabbera HDMI ani implementacji.
- Ocena asystenta: AprilTag zamiast trenowanego detektora aut, preferowany widok
  z góry, dobór według rzeczywistego trybu wideo i opóźnienia. HDMI nie gwarantuje
  jakości; 4K wejścia grabbera nie musi oznaczać przechwytywania w 4K.
- Obliczenia pełnego kadru i ograniczenia 30 fps dopisano do dokumentu budżetu
  i prędkości. Cel 1–3 mm nadal niepotwierdzony sprzętowo.

## 2026-12-13 — osobna makieta 1 × 1 m i roboczo 20 aut

- Źródło: użytkownik poprosił o przemyślenie miasta na płycie 1 × 1 m,
  następnie wybrał „Miasteczko i trasy: roboczo 20 aut, miejsca dla wszystkich,
  mniej parkingów”. Auta nadal 60 × 28 × 25 mm; starsze mapy zachowano.
- Propozycja asystenta CT-01: osiem budynków, dwa parkingi po 10 miejsc,
  jednokierunkowa pętla i dwa skróty, rondo Ø210 mm, jedno skrzyżowanie
  z sygnalizacją. To szkic do oceny, nie zatwierdzona geometria wykonawcza.
- Sprawdzono obrysy, pojemność statyczną i graf kierunków. Pełne manewry
  nowej mapy nie są zweryfikowane; dotychczasowe próby TR-02 nie wystarczają.
  Brak dodatkowych miejsc przy pełnym postoju wymaga koordynacji wyjazdów.
- Dokumentacja: `layouts/concepts/compact-town/v01/README.md`, PNG/SVG,
  geometria i ograniczony raport kontroli. Bez aplikacji, firmware i zakupów.
  Mniejsza płyta nie oznacza zatwierdzenia kamer ani potwierdzenia 1–3 mm.

## 2026-12-13 — CT-02: powiększenie, więcej ulic i o 5 miejsc mniej

- Źródło: użytkownik polecił „delikatnie powiększ mapę i dodaj więcej ulic,
  zmniejsz liczbę miejsc parkingowych o 5”. Roboczo dobrano 1200 × 1200 mm;
  dokładny wymiar i rozmieszczenie są propozycją asystenta.
- Dodano trzy połączenia uliczne i drugie skrzyżowanie ze światłami. P1 ma
  8 miejsc, P2 ma 7, łącznie 15 zamiast 20. Zachowano auto 60 × 28 × 25 mm,
  jezdnie 70 mm, alejki 140 mm i osiem budynków. Wcześniejsze mapy zachowano.
- Floty nie zmniejszono: 20 aut, więc pięć nie ma stanowiska. Najnowsza prośba
  zmienia wcześniejszy bilans pełnego postoju; nie wymaga ciągłego ruchu pięciu
  aut. Mogą być poza płytą, a pełny postój/ładowanie wymaga dalszego ustalenia.
- Sprawdzono obrysy i graf kierunków, nie pełne manewry czy fazy świateł.
  Dokumentacja: `layouts/concepts/compact-town/v02/README.md` i towarzyszące
  PNG/SVG/JSON. Nadal bez aplikacji i firmware.

## 2026-12-13 — preferencja obrazu TR-02 względem map kompaktowych

- Źródło: użytkownik załączył obraz TR-02 i napisał, że nadal woli ten obrazek.
- Zapisano preferencję. Nie wywnioskowano z niej zgody na ponowne powiększenie
  do 2800 × 2100 mm, przywrócenie 40 stanowisk ani zwiększenie floty.
- Ocena asystenta: nieregularne kwartały, rozproszone parkingi i różnorodne
  trasy lepiej odpowiadają charakterowi miasteczka niż dwa dominujące parkingi
  w CT-01/CT-02. To interpretacja asystenta, nie dodatkowa wypowiedź użytkownika.
- Kolejny gabaryt pozostaje do rozstrzygnięcia. Brak nowego rysunku i zmian
  geometrii istniejących map; zaktualizowano pamięć projektu.

## 2026-12-13 — CT-03: charakter TR-02 na 1,2 × 1,2 m

- Źródło: użytkownik wybrał odtworzenie charakteru TR-02 na 1,2 × 1,2 m,
  z 15 miejscami, krętymi ulicami, nieregularnymi skrzyżowaniami i kilkoma
  mniejszymi parkingami. Nadal bez programowania. Gabaryt został rozstrzygnięty.
- Propozycja asystenta: 2 ronda, 2 skrzyżowania ze światłami, 9 budynków,
  parkingi 4 + 4 + 4 + 3 oraz ulice dwu- i jednokierunkowe. Flota nadal 20.
  Nie pomniejszono auta 60 × 28 × 25 mm ani stanowisk 76 × 44 mm.
- Cztery parkingi mają pojedynczy rząd i alejkę 140 mm. Moduł ma rezerwę
  100 mm za ostatnim miejscem i 24 mm przed pierwszym, połączone z dojazdami.
  To zmiana względem CT-02, oparta na lokalnym modelu manewru TR-02.
- Sprawdzono 15 lokalnych wjazdów tyłem i 15 wyjazdów przodem przy R70
  oraz marginesie 3 mm, obrysy i graf. Nie zweryfikowano torów dojazdów,
  włączania na właściwy pas, skrzyżowań, mijania na łukach ani faz świateł.
- Wyniki w `layouts/concepts/compact-town/v03/README.md`, PNG/SVG, geometrii,
  raporcie i lokalnych torach parkowania. Starsze mapy zachowano bez zmian.

## 2026-12-13 — CT-04: kontrola pełnych dojazdów i skrętów

- Źródło: użytkownik zaakceptował charakter CT-03 i zlecił kontrolę dojazdów,
  skrzyżowań oraz rond z korektami ciasnych miejsc, nadal bez programowania.
- Przyjęty model pozostaje 60 × 28 mm, R70 tylnej osi i margines 3 mm.
  P1 przesunięto o 20 mm wstecz wzdłuż alejki i usunięto początkowy odcinek
  24 mm; zachowano zatoki i 100 mm za ostatnim miejscem. Poprawiono osiem
  dojazdów i dodano około 155 cm² ulicznej nawierzchni. Ronda i budynki bez zmiany.
- Po ponownym odczycie danych przeszło 95 torów: 30 pełnych manewrów
  parkingowych, 24 połączenia ulic, 18 relacji rond i 23 tory pasów. Sprawdzono
  postoje przed ulicą, brak kolizji z innymi zaparkowanymi autami oraz mijanie
  poza obszarami podejść. 24 połączenia obejmują też 9 przejść między łukami.
- Proponowana organizacja: parkingi tylko z prawymi skrętami, zawracanie
  na rondach, rezerwacja przecinających się obwiedni, wspólne rezerwacje
  przy krótkich S08/S13. Nie zatwierdza to równoczesnej jazdy po wszystkich torach.
- Ograniczenia: założenia mechaniczne niezmierzone, brak dynamiki, oceny
  kolejek i faz świateł. Wynik w `layouts/concepts/compact-town/v04/README.md`,
  PNG/SVG, geometrii, torach i raportach. Bez aplikacji/firmware, starsze mapy zachowano.
