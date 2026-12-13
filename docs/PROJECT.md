# Townloop

Małe żyjące miasteczko: najpierw symulacja webowa, następnie fizyczna makieta
około 1 × 1 m wykorzystująca wspólny rdzeń zachowań i sterowania.
Od 2026-12-12 rozwijamy też osobną, większą mapę z siatką ulic i objazdami;
nie zastępuje ona pierwszego miasteczka.

## Wymagania użytkownika

- Najpierw wspólnie dopracowujemy mapę jako prosty PNG/JPG, potem tworzymy program.
- Układ cyfrowy i fizyczny ma odpowiadać sobie 1:1: te same pozycje i orientacje
  budynków, dróg, skrzyżowań i wyposażenia. Nie chodzi o skalę 1:1 względem realnego miasta.
- Pierwszy rzut ma pokazywać budynki, drogi, światła, przejścia i znaki, w tym
  pierwszeństwo i STOP. Układ jest propozycją do kolejnych poprawek użytkownika.
- Web lub desktop pozostają otwarte. Docelowo także aplikacja mobilna, poza obecnym zakresem.
- Niska zabudowa, osiedle, miejsce pracy, komisariat i szpital; kilka ulic,
  sygnalizacja i przejście dla pieszych.
- Cała flota liczy około 20–30 samochodów. Tylko część jest jednocześnie w ruchu;
  pozostałe mogą parkować. Mieszkańcy mają rytm dnia i dojeżdżają do pracy.
- Mapa ma zapewniać postój całej floty, także 30 aut, oraz osobną przestrzeń
  do manewrowania i wyjazdu bez stałego zastawiania się samochodów.
  Wyjątek wybrany 2026-12-13: nowy wariant CT-01 na płycie 1 × 1 m ma roboczo
  20 aut i miejsca dla wszystkich; priorytetem są miasteczko i alternatywne trasy.
  Następnie użytkownik zlecił odjęcie 5 miejsc: CT-02 ma 15 miejsc i nadal
  flotę 20 aut, więc nie spełnia pełnego postoju floty na stanowiskach.
- Wybór najkrótszej lub najszybszej drogi zależnie od ruchu i świateł.
- Kolizje uruchamiają reakcję policji i obsługę zdarzenia, w tym mandat.
- Wersja fizyczna obejmuje ruch samochodów, światła uliczne i oświetlenie domów.
- Napęd i aktywny skręt znajdują się w każdym aucie (decyzja 2026-12-09).
  Konkretna mechanika, lokalizacja i łączność pozostają do doboru.
- Decyzja 2026-12-12: centralne zarządzanie ruchem; każde auto ma unikalne ID
  i wykonuje polecenia. Lokalizacja ma pochodzić z czujników w planszy,
  bez kamer nad makietą. Plansza ma samoczynnie odzyskiwać ID po przestawieniu
  auta, bez obowiązkowego stanowiska rejestracji. Technologia pomiaru otwarta.
  Późniejsze doprecyzowanie: powrót do oceny radia; dopuszczone podniesione kotwice
  na obwodzie i dodatkowe przy drogach. Makieta prawdopodobnie drukowana 3D.
  To rozszerzenie montażu kotwic radiowych, nie zgoda na kamery nad makietą.
  Najnowsza propozycja użytkownika: dwa znaczniki `{uid}-front`/`{uid}-back`
  nieco nad dachem każdego auta; 16 kotwic (8 na krawędziach i 8 na budynkach,
  sygnalizacji, latarniach). Wariant do weryfikacji, dokładność niepotwierdzona.
  Następnie użytkownik zlecił [ponowną analizę kamer nad makietą](research/2026-12-12-overhead-camera-localization.md);
  nie zatwierdził jeszcze zmiany wcześniejszego ograniczenia ani rezygnacji z UWB.
  [Przegląd narzędzi optycznych z 2026-12-13](research/2026-12-13-optical-tracking-tools.md)
  porównuje gotowe systemy oraz kamery przemysłowe; brak wyboru i zakupów.
  Kolejne zlecenie: [lokalizacja bez kamer z priorytetem dokładności](research/2026-12-13-camera-free-precision-localization.md).
  Porównano profesjonalne EM, Lighthouse, radar, PSD, UWB, ultradźwięki i metrologię.
  Nie potwierdzono gotowego systemu 1–3 mm dla 30 aut; brak nowego wyboru technologii.
  Aktualizacja 2026-12-13: użytkownik **dopuścił czujniki na autach**, a następnie
  odrzucił Lighthouse ze względu na koszt. Budżet całej lokalizacji 30 aut wynosi
  **1000 PLN**, bez napędu, akumulatorów i makiety. Kamery nie zostały ponownie
  zatwierdzone. [Budżet i robocze prędkości](research/2026-12-13-localization-budget-and-speeds.md).
- Dostępne: Arduino Uno, Raspberry Pi (model nieustalony), prawdopodobnie
  Arduino Nano BLE. Dopuszczalny zakup dodatkowej elektroniki; budżet poza
  lokalizacją pozostaje nieustalony.
- Modele 3D, pliki do druku, schematy i lista zakupów powstaną przy pracach
  nad wersją fizyczną.
- GitHub Pages publikuje się po pushu do `main`. Push tagu tworzy release
  zawierający docelowo wszystko potrzebne nowemu użytkownikowi.

## Propozycja architektury — jeszcze do uzgodnienia

Oddzielny rdzeń: zegar, harmonogramy, sieć drogowa, trasy, sygnalizacja i zdarzenia.
Widok webowy oraz adapter fizyczny korzystają z tego samego modelu. Pozycja zadana
auta nie jest pozycją zmierzoną: sprzęt wymaga pomiarów, potwierdzeń, limitów czasu
i zachowania po utracie łączności. Kontroler makiety powinien działać bez otwartej
karty przeglądarki. GitHub Pages hostuje statyczny interfejs; lokalny kontroler
sprzętu będzie osobnym procesem, a sposób połączenia pozostaje otwarty.

Proponowana mapa: 6–8 domów, miejsce pracy, sklep, komisariat, szpital,
dwie alternatywne drogi między osiedlem a pracą i parkingi przy celach podróży.
24 auta to propozycja punktu startowego, nie osobne zatwierdzone wymaganie.

Najpierw jeden samochód i skrzyżowanie, potem cała flota i rytm dnia,
następnie objazdy oraz obsługa kolizji. Przed produkcją makiety potrzebny jest
fizyczny prototyp jednego samochodu z zakrętem, zatrzymaniem i pomiarem położenia.
Fizyczne kolizje można odwzorować logiczną blokadą i zatrzymaniem aut.

[Analiza komunikacji auto–plansza](research/2026-12-12-vehicle-board-communication.md)
oddziela radio, fizyczne ID i pomiar pozycji. Kandydaci asystenta: kodowane
nadajniki IR pod autami i fotodetektory w planszy albo aktywne znaczniki magnetyczne;
BLE z dwiema bramkami dla floty. To propozycje do próby, nie zatwierdzone części.
Samo RFID na skrzyżowaniach i pasywne magnesy z podtrzymywaniem śladu nie
spełniają automatycznego rozpoznania po przestawieniu w dowolne miejsce.

[Analiza aktywnej lokalizacji magnetycznej ML-01](research/magnetic-localization-v01/README.md)
zawiera kandydatów cewek/sterowników, rezerwy w aucie, odbiorniki i skalowanie
30 aut. Nie potwierdza dokładności 1–3 mm, działania wybranej cewki jako anteny
ani pełnego montażu. Użytkownik następnie odrzucił ten wariant i zlecił ocenę
czujników w jezdni; [porównanie](research/2026-12-12-localization-options.md)
oddziela proste punkty detekcji od pełnego pomiaru optycznego. Brak wyboru technologii.

## Robocze wymiary — propozycja wariantu 04

[Plan wymiarowy i warunki kontroli](../layouts/concepts/v04/README.md): płyta
1000 × 1000 mm, auto 45 × 22 mm, rozstaw osi 27 mm, minimalny promień toru
tylnej osi 55 mm. Jezdnie 90 mm, stanowiska 60 × 36 mm, alejki 100 mm.
Zachowano 34 miejsca (30 ogólnych + 4 służbowe). Kontrola geometryczna jest
pozytywna dla przyjętych obrysów i torów; wymaga cofania oraz rozdzielania
manewrów w czasie. Gabaryt elektroniki, mechanika i dokładność prowadzenia
muszą zostać sprawdzone na prototypie. Wymiary nie są jeszcze zatwierdzoną
specyfikacją sprzętu. SVG i PNG są dokumentacją mapy, nie aplikacją.

[Przegląd podzespołów i architektur ruchu](research/2026-12-09-vehicle-feasibility.md)
nie potwierdził jeszcze kompletnego zestawu w 45 × 22 mm. Użytkownik następnie
wybrał napęd i aktywny skręt w każdym aucie oraz zlecił
[rozmieszczenie dla 60 × 28 × 25 mm](research/vehicle-60-v01/README.md).
Kandydat na ogniwo: EFLB1501S25, 150 mAh 1S, nominalnie 37,5 × 12,2 × 5,5 mm,
ciągły limit 3,75 A. Warstwy: napęd, własna PCB, wyjmowany akumulator.
Mechanika przekładni i skrętu, rzeczywiste luzy, PCB i złącza wymagają próby.
Obrys większego auta nie jest zatwierdzoną zmianą geometrii miasta.

[Dopracowanie mechaniki v02](research/vehicle-60-v02/README.md) proponuje kompletny
napęd SOL-EXPERT G90M, oś skrętną 31153 i tylne koła 31155 Ø8,5. Zachowuje serwo
i ogniwo v01, podnosi elektronikę/tackę i przesuwa osie. Wybrane luzy kół po
roboczej rezerwie 0,3 mm wynoszą około 1,2–1,3 mm. Pełne pasowanie, kinematyka
cięgna i promień pozostają niepotwierdzone. G90M wymaga zasilania do 4,0 V;
proponowana szyna silnika 3,0 V. Tył sztywny, bez dyferencjału, wymaga próby tarcia.

## Druga mapa — Manhattan Grid

Użytkownik zlecił dodatkowy, niezależny układ inspirowany siatką ulic NYC:
liczne skrzyżowania, ulice jednokierunkowe, kilka sygnalizacji, pierwszeństwo,
STOP i wybór między trasą najkrótszą a najszybszą zależnie od korków.
Rozmiar nowej makiety pozostawił do zaproponowania; pierwsza mapa ma pozostać.

[Koncepcja MG-01](../layouts/concepts/manhattan-grid/v01/README.md): 1800 × 1800 mm,
25 węzłów (21 skrzyżowań + 4 narożniki), 8 sygnalizacji, 6 skrzyżowań ze STOP
na wlocie i 7 z pierwszeństwem, dwukierunkowa obwodnica. 36 miejsc parkingowych
dla niezmienionej floty 20–30 aut. Niska zabudowa, nie kopia rzeczywistego NYC.
Przykład A–B: umowne 1 km / 5:28 przez zator albo 1,5 km / 3:00 objazdem.
Odległości i czasy scenariusza są oddzielone od wymiarów i zegara fizycznego.
Sprawdzono graf kierunków; łuki i parkowanie nie są jeszcze zweryfikowane.

## Trzecia mapa — Piotrków Trybunalski

Użytkownik zlecił dodatkową, uproszczoną mapę Piotrkowa, przekazując zrzut
fragmentu przy Rondzie Sulejowskim. [Koncepcja PT-01](../layouts/concepts/piotrkow/v01/README.md)
zachowuje wybrane powiązania ulic, Strawę, Zamek i Mediatekę. Propozycja
asystenta: płyta 2000 × 1600 mm, trzy ronda, trzy lokalizacje świateł,
36 stanowisk i trzy trasy między Curie / Garbarską a Sulejowską / Wyzwolenia.
Parkingi, organizacja ruchu i wymiary są dodatkami Townloop, nie inwentaryzacją
obecnego miasta. Bez skali geograficznej i bez weryfikacji fizycznych manewrów.
Pierwsze miasto i Manhattan Grid pozostają bez zmian. Nadal tylko statyczne mapy.

## Aktualna koncepcja miasteczka — od dróg do zabudowy

Użytkownik zlecił nową mapę łączącą doświadczenia trzech wcześniejszych:
nieregularne ulice i skrzyżowania, ronda, sygnalizację, pierwszeństwo i ruch
jednokierunkowy. Pierwszy etap obejmował tylko drogi z rezerwami pod osiedla,
obiekty publiczne i parkingi, bez implementacji programu.

[TR-01](../layouts/concepts/town-roads/v01/README.md) to propozycja asystenta:
2400 × 1800 mm, 3 ronda, 5 skrzyżowań ze światłami, 3 z pierwszeństwem,
4 jednokierunkowe ulice i 10 wolnych obszarów między drogami. Sieć zamknięta
na płycie ma trzy odrębne korytarze zachód–wschód. Starsze mapy zachowano.
Wymiar płyty, geometria i organizacja ruchu pozostają do oceny; test grafu
nie zatwierdza jeszcze fizycznych skrętów ani pojemności parkingowej.

Użytkownik następnie zaakceptował program 13 budynków i zlecił naniesienie
parkingów z kontrolą dojazdów. Wybrał **robocze powiększenie do 2800 × 2100 mm**,
zachowując pełny zestaw i 40 miejsc. [TR-02](../layouts/concepts/town-roads/v02/README.md)
zawiera 6 parkingów, osobne wjazdy/wyjazdy, dwa osiedla, pracę, centrum,
komisariat i szpital. Osie dróg powiększono 7/6 przy zachowaniu szerokości.
Z04 pozostaje wolna; flota nadal 20–30 pojazdów.

Próba 80 manewrów dla auta 60 × 28 mm i R70 przeszła z marginesami obrysów
3 mm. Założenia: stanowiska 76 × 44 mm, alejki 140 mm, jeden ruchomy pojazd
na parking wraz z dojazdami. Służby mają własne miejsca, wspólne dojazdy.
To geometryczna propozycja, nie potwierdzenie sprzętu ani całej organizacji ruchu.
Chodniki, pełne tory skrzyżowań, fazy świateł i program są kolejnymi etapami.

## Nowy wariant kompaktowy — 1 × 1 m

Użytkownik zlecił ponowne przemyślenie miasta na płycie 1000 × 1000 mm.
Wybrał miasteczko i trasy, **roboczo 20 aut z miejscami dla wszystkich** oraz
mniej parkingów. Auta pozostają 60 × 28 × 25 mm. Nie pomniejszamy istniejącej
mapy wraz z szerokościami jezdni; wcześniejsze warianty zachowujemy.

[CT-01](../layouts/concepts/compact-town/v01/README.md) to propozycja asystenta:
osiem budynków, dwa parkingi po 10 miejsc, jednokierunkowa pętla i dwa skróty,
rondo Ø210 mm, jedno skrzyżowanie z sygnalizacją. Ulice 70 mm, miejsca 76 × 44 mm,
alejki 140 mm. Sprawdzono obrysy i kierunki połączeń; pełne manewry nie są
zweryfikowane. Dokładnie 20 miejsc wymaga koordynacji wyjazdów przy pełnym
postoju. Układ i podział 18 aut ogólnych + 2 służbowe pozostają do oceny.
Nowa powierzchnia poprawia teoretyczną gęstość pikseli kamery, ale nie potwierdza
celu 1–3 mm ani wyboru lokalizacji. Nadal projektujemy mapę, bez programu.

### Rewizja CT-02 — więcej ulic, 15 miejsc

Użytkownik zlecił lekkie powiększenie mapy, więcej ulic i redukcję miejsc o pięć.
[CT-02](../layouts/concepts/compact-town/v02/README.md) ma roboczo dobraną płytę
1200 × 1200 mm, 3 dodatkowe połączenia uliczne, 2 skrzyżowania ze światłami,
8 budynków i parkingi 8 + 7. Auta i szerokości ulic nie są przeskalowane.
Flota nadal 20; co najmniej pięć aut musi być poza miejscami (na drogach albo
poza płytą). To jawna zmiana bilansu postoju, nie zgoda na zmniejszenie floty.
Starsze warianty zachowano. Sprawdzono obrysy i graf; pełne manewry nadal otwarte.

### Preferencja po porównaniu wariantów

2026-12-13 użytkownik ponownie wskazał obraz TR-02 jako preferowany względem
wariantów kompaktowych. To preferencja przedstawionego układu, nie jednoznaczne
zatwierdzenie powrotu do 2800 × 2100 mm, 40 miejsc lub floty 20–30 aut.
Przed kolejną mapą trzeba rozstrzygnąć, czy wracamy do większego gabarytu,
czy projektujemy mniejszy układ inspirowany TR-02. Dotychczasowych map nie zmieniono.

### CT-03 — odtworzenie charakteru TR-02 w małym gabarycie

Użytkownik następnie wybrał **1200 × 1200 mm i 15 miejsc**, kręte ulice,
nieregularne skrzyżowania i kilka mniejszych parkingów zamiast dwóch dużych.
[CT-03](../layouts/concepts/compact-town/v03/README.md) proponuje dwa ronda,
dwa skrzyżowania z sygnalizacją, dwukierunkową pętlę i ulicę środkową,
jednokierunkowe łączniki, dziewięć budynków oraz parkingi 4 + 4 + 4 + 3.
Auto nadal 60 × 28 × 25 mm, aleje parkingowe 140 mm, stanowiska 76 × 44 mm.
Geometria pozostaje propozycją do oceny. Sprawdzono 30 lokalnych manewrów
parkingowych, obrysy i graf; nie pełne tory dojazdów i skrzyżowań. Flota 20
nie mieści się w całości na 15 stanowiskach. Starsze mapy zachowano, bez programu.

### CT-04 — dojazdy i skręty po kontroli obwiedni

Użytkownik zlecił kontrolę pełnych dojazdów, skrzyżowań i rond oraz korekty
ciasnych miejsc. [CT-04](../layouts/concepts/compact-town/v04/README.md) zachowuje
gabaryt, 15 stanowisk i 9 budynków. Przesunięto P1 o 20 mm, usunięto jego
początkowy odcinek 24 mm, poprawiono osiem dojazdów i lokalnie poszerzono ulice.
Sprawdzono 30 pełnych manewrów parkowania, 24 połączenia ulic, 18 relacji rond
i 23 tory pasów; wynik ponownie potwierdzono z zapisanych danych. Model zakłada
R70 i margines 3 mm. Wjazdy i wyjazdy parkingowe tylko w prawo; rondo umożliwia
zawracanie. Kolidujące manewry trzeba rezerwować, a krótkich S08/S13 nie używać
do oczekiwania. Nadal brak próby fizycznej, dynamiki, faz świateł i wyposażenia.
To projekt geometryczny, bez aplikacji i firmware, nie gotowa makieta do produkcji.

## Otwarte decyzje

- Obserwacja autonomicznego miasta czy także ręczne ingerencje w ruch?
- Widok 2D czy 3D, język i biblioteki aplikacji?
- Czy piesi mają poruszać się także fizycznie?
- Skala, finalne gabaryty aut, promienie skrętu i szczegóły mechaniki napędu i skrętu?
- Dokładne modele posiadanych płytek, budżet i protokół komunikacji?
- Licencja kodu, dokumentacji i modeli przed dystrybucją do ponownego użycia?

## Struktura rozwijana w miarę potrzeb

| Obszar | Katalog | Kiedy powstaje |
| --- | --- | --- |
| Dokumentacja i ustalenia | `docs/` | Teraz |
| GitHub Pages | `site/` | Teraz, strona informacyjna |
| Automatyzacja i wydania | `.github/workflows/`, `scripts/`, `release/`, `tests/` | Teraz |
| Panel użytkownika i kontroler | `apps/` | Przy implementacji |
| Wspólny rdzeń i protokoły | `packages/` | Po wyborze stosu |
| Oprogramowanie płytek | `firmware/` | Przy wyborze sprzętu |
| Mapy i kalibracja makiet | `layouts/` | Przy pierwszym formacie mapy |
| Schematy, BOM i montaż | `hardware/` | Przy prototypie fizycznym |
| Modele źródłowe i eksporty do druku | `fabrication/` | Przy pierwszych modelach |
| Skille projektowe | `.agents/skills/` | Utworzone: symulacja, elektronika, druk i wydania |

Szczegóły wcześniejszego brainstormingu zachowano w
[notatkach wejściowych](planning/2026-12-08-brainstorming.txt). Aktualny stan
i rozstrzygnięcia mają pierwszeństwo przed historycznymi notatkami.
