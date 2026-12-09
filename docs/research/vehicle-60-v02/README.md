# Mechanika samochodu 60 × 28 × 25 mm — v02

2026-12-09. Dobór do jednego prototypu. Bez zmiany mapy, aplikacji i firmware.

**Rekomendacja:** SOL-EXPERT G90M jako kompletny napęd z osią poprzeczną oraz
SOL-EXPERT 31153 jako gotowa przednia oś skrętna. Zastępujemy Pololu 2359
i niedobraną przekładnię kątową. Zachowujemy serwo PA030120-01 i akumulator
EFLB1501S25 z v01. Koła zmniejszamy do Ø8,5 mm.

**Wynik sprawdzenia:** jest układ z obliczonym zapasem wokół kół około 1,2–1,3 mm
po odjęciu roboczej rezerwy 0,3 mm. Nie można jeszcze potwierdzić kompletnego
spasowania mechanizmu: brakuje zwymiarowanego wyjścia i uszu serwa, pełnych danych
kinematycznych osi oraz tolerancji kompletnego napędu. Dobór jest konkretny,
ale nie jest gwarancją montażu bez dopasowania części.

![Układ mechaniczny](mechanics-layout.png)

## Konkretny zestaw

| Część | Ilość na auto | Dobór i niezbędna obróbka |
| --- | --- | --- |
| **SOL-EXPERT G90M**, EAN 4037373003051 | 1 | Zmontowany napęd 90:1 z M705 i osią Ø1 mm; preferowany zamiast samodzielnego składania drobnych zębatek |
| **SOL-EXPERT 31153** | 1 | Zmontowana oś skrętna, zwrotnice, poprzeczny drążek, mocowanie i przednie koła; rozstaw kół 16,5 mm |
| **SOL-EXPERT 31155** | 1 komplet | Dwa tylne koła Ø8,5; felgi Ø5,35, otwory Ø0,9 — wymagają dopasowania do osi Ø1 |
| **Pingzheng PA030120-01** | 1 | Serwo z v01, korpus 13,5 × 6,2 × 16; fabryczny orczyk 24T / Ø2,9 |
| **KAVAN KAV60.519.0,5** | 1 odcinek | Stalowy drut Ø0,5 na popychacz, końce gięte Z; własny kształt przestrzenny, długość po pomiarze zaczepów |
| **E-flite EFLB1501S25** | 1 | Zachowany pakiet 1S 150 mAh z v01 |
| **TL-M01, TL-M02, TL-M03** — części własne | 1 zestaw | Kołyska napędu, uchwyt osi/ograniczniki, kołyska serwa i zaczep popychacza; poniżej budżety, jeszcze bez CAD/STL |

G90M zawiera stopień ślimakowy, kolejne koła zębate, obudowę, łożyskowanie
ślizgowe i wyjściową oś. Nie dokładamy osobnego kompletu stożkowych kół,
sprzęgła ani łożysk kulkowych. Alternatywny G90 to zestaw do złożenia tego napędu.
Instrukcja G90 z kwietnia 2017 podaje oś długości 24 mm; długość osi otrzymanego
G90M trzeba potwierdzić. Nie kupujemy G9012 ani G90912 jako rzekomo równoważnych.

Odrzucony wariant: Pololu 2359 + SOL-EXPERT 64005 (koła stożkowe m0,2, z20,
Ø4,5). Para istnieje, lecz otwór opisany jako 1,8–2 mm nie jest potwierdzonym
pasowaniem na nylonowy wał D Ø2 Pololu. Dochodzą piasty, podparcie osi i ustawienie
zazębienia. G90M usuwa te niezależne interfejsy i jest lepszy do pierwszej próby.

## Napęd i tylne koła

Uwaga na wymiary katalogowe: **15 × 6 × 6 mm nie obejmuje silnika**.
Instrukcja pokazuje korpus długości 15,2 mm i maksymalną szerokość 8 mm;
silnik M700/M705 ma Ø7 × 16 mm. Przyjmujemy konserwatywnie długość
16 + 15,2 = **31,2 mm**, bez odejmowania ich zakładki montażowej. Nie jest
to gwarantowany maksymalny wymiar zespołu. Z przewodami rezerwujemy około 33 mm.

Układ poziomy: silnik wzdłuż auta, przed tylną osią. Środek osi roboczo
X=52, Z=4,25. Jej dokładny offset względem obudowy nie jest wymiarowany
w dostępnej instrukcji; X=52 jest celem montażowym wymagającym dopasowania.

Tylne koła ustawiamy w rozstawie środków 16,5 mm. Obrys na wprost ma 19 mm
szerokości. Fabryczną oś trzeba skrócić symetrycznie, nominalnie do około 18–19 mm,
po pomiarze głębokości piast. Nie ciąć według samego obrysu opony.
Chronić przekładnię przed opiłkami i nie przenosić siły wciskania przez zębatki.
Różnica otwór 0,9 / wał 1,0 wynosi 0,1 mm średnicowo: nie deklarujemy tego
jako bezpiecznego wcisku. Piasty rozwiercić osiowo, stopniowo dopasowując do
pomierzonego wału; mocowanie i bicie sprawdzić na jednym komplecie.

W v02 oba tylne koła są połączone sztywno — to prostszy montaż niż proponowane
w v01 jedno koło swobodne. **Nie ma mechanizmu różnicowego.** Na zakręcie jedno
lub oba koła muszą się nieco ślizgać: dla R55 i rozstawu 16,5 mm stosunek długości
torów to 63,25/46,75 ≈ 1,35. Trzeba zmierzyć opory, prąd, promień i powtarzalność
na docelowej nawierzchni. Jeżeli sztywna oś powoduje podskakiwanie lub duży błąd
prowadzenia, ten wariant nie przechodzi odbioru; nie maskować tego samą kalibracją.

Kołyska TL-M01: podpory boczne przy X=40…54, do |Y|=5; opaska silnika
przy X=26…37, do |Y|=4,5. Nie dodawać szerokiego uchwytu przed silnikiem —
tam przechodzi obwiednia koła. Mocować za obudowę, nie blokować osi i nie
wypełniać klejem szczelin łożyskowych. Materiał oraz pasowania uchwytów
wymagają próbki; ramki na rysunku nie są plikami do druku.

## Skręt

31153 zastępuje własne zwrotnice i poprzeczny drążek. Oś montujemy tak,
aby drążek znajdował się **za osią**, przy ramionach zwróconych do środka.
To preferowana orientacja do sprawdzenia dodatniego Ackermanna. Mocowanie osi
blokujemy przed nieplanowanym kołysaniem w pierwszym podwoziu.
Fabrycznej geometrii nie nazywamy idealnym Ackermannem: producent nie podaje
kątów ani położenia wszystkich przegubów. Koło wewnętrzne ma skręcać mocniej
niż zewnętrzne; dla idealnego R55 i rozstawu osi 34,5 mm cel wynosi około
36,4° / 28,6°. Drążek z przodu przy ramionach skierowanych do środka może
dać odwrotny Ackermann, dlatego odrzucamy ten prostszy przebieg cięgna.
Oba kąty trzeba zmierzyć pod obciążeniem i w obu kierunkach skrętu.

Tor siły: serwo → fabryczny orczyk → gięty popychacz Ø0,5 → dodatkowy zaczep
na fabrycznym drążku → obie zwrotnice. Zaczep ma poruszać się z drążkiem,
nie być przyklejony do nieruchomej belki. Docelowy zaczep TL-M02 wymaga
pomiaru drążka; nie ma dowodu, że fabryczny element posiada odpowiedni otwór.
Nie wiercić zwrotnicy ani drążka w ciemno.

Propozycja orczyka: punkt popychacza **r=4 mm** od osi serwa, pojedyncze ramię,
pozostałe ramiona usunięte. Przy ±40° daje to poprzeczne przemieszczenie punktu
±2,57 mm. To dostępny ruch końca orczyka, **nie dowód takiego samego ruchu
drążka**: skośny popychacz i jego przeguby zmieniają przełożenie.
Fabryczny skok serwa i długość ramienia trzeba sprawdzić przed obróbką.

Wyjście serwa skierowane w dół. Popychacz omija belkę **górą**: po wyjściu
spod serwa, w okolicy X=11, przechodzi na Z≈10,5, biegnie nad osią i schodzi
do zaczepu drążka za osią, orientacyjnie przy X≈21,8. Drut Ø0,5 na tej wysokości
ma nominalnie 0,8 mm do góry centralnego mocowania osi (Z≈9,45), 1,75 mm
do góry opony i 1,25 mm do PCB. Te luzy dotyczą prostego górnego odcinka;
kolana i ich ruch wymagają osobnej kontroli po pomiarze położenia zaczepów.
W miejscu drążka i końcówek Z podłoga musi mieć wycięcie. Zostawić co najmniej
0,5 mm luzu od ruchomego drążka do uchwytu/podłogi po uwzględnieniu luzów montażu.
Zakończenia Z muszą swobodnie obracać się w otworach; po pomiarze drutu punkt
startowy to otwór 0,6 mm, nie zatwierdzona tolerancja produkcyjna.

Cel użytkowy to około 36° na kole wewnętrznym, ale najpierw ustawić mniejszy
skok i sprawdzić, czy nic się nie klinuje. Do analizy przestrzeni przyjęto każde
koło niezależnie w zakresie **−40…+40°**. To zapas geometryczny, nie obietnica,
że 31153 mechanicznie osiąga taki zakres. Ograniczniki na uchwycie powinny
zatrzymać mechanizm przed ocieraniem; sterowanie nie może stale dociskać serwa
do ogranicznika. Rzeczywista zależność kątów obu kół i wymagany skok popychacza
pozostają najważniejszym niezamkniętym pomiarem tego doboru.

## Rozmieszczenie i luzy

Układ współrzędnych jak v01: X od przodu ku tyłowi, Y w poprzek, Z od podłoża.
Obrys 60 × 28 × 25; ścianki roboczo 0,8, wewnętrzna szerokość 26,4.

| Element | X | Y | Z | Charakter danych |
| --- | --- | --- | --- | --- |
| Serwo z mocowaniem | 2…10,2 | −8…8 | 5,2…22,5 | Zachowana rezerwa v01, uszy nadal niepotwierdzone |
| Orczyk | 2…10,5 | −9…9 | 1…5,2 | Rezerwa projektowa, położenie wału do pomiaru |
| Górny odcinek popychacza | około 11…21,8 | wokół osi auta | środek około 10,5 | Przestrzenny popychacz nad belką, kolana niezweryfikowane |
| Przednia oś | środek 17,5 | środki kół ±8,25 | środek 4,25 | 31153, nowa pozycja |
| Silnik M705 | 23,5…39,5 | −3,5…3,5 | w rezerwie 1…11 | Oś silnika ustalona przez przekładnię |
| Przekładnia | 39,5…54,7 | −4…4 | w rezerwie 1…11 | Konserwatywny podział obrysu, offset osi do pomiaru |
| Tylna oś | cel 52 | środki kół ±8,25 | środek 4,25 | Rozstaw osi nominalnie 34,5 |
| Własna PCB, całość z częściami | 11,5…44,5 | −11,5…11,5 | 12…15 | Nadal budżet 33 × 23 × 3, nie projekt PCB |
| Tacka ogniwa | 20…59 | −7,1…7,1 | 16…16,5 | Podniesiona względem v01 |
| Akumulator nominalny | 20,75…58,25 | −6,1…6,1 | 17…22,5 | Bez zmiany modelu |
| Komora ogniwa | 20…59 | −7,1…7,1 | 16,5…23,5 | 39 × 14,2 × 7 |
| Wtyk baterii | 14…20 | −3…3 | 16,5…22,5 | Rezerwa 6 × 6 × 6 |

Nominalna wysokość 31153 wynika z rysunku: góra mocowania 5,2 mm nad osią,
najniższy element około 3,45 mm pod osią. Daje to Z≈0,8…9,45 przy kołach Ø8,5.
Nie dodawać pełnej podłogi pod osią. Prześwit 0,8 mm jest mały i wymaga płaskiej
nawierzchni. Dla G90 rezerwa Z=1…11 jest **założeniem montażowym**: wysokość
zespołu podano, ale nie zwymiarowano precyzyjnie jej położenia względem osi.

Kontrola obrysu kół uwzględnia odsunięcie środka opony od sworznia zwrotnicy.
To poprawia uproszczenie v01, gdzie obrót następował wokół środka koła.
Przyjęto oponę Ø8,5 × 2,5 (szerokość wyprowadzona z 19 − 16,5), środki kół
±8,25 i położenie sworzni w zakresie |Y|=5,5…7,0. Ten zakres obejmuje odczyt
rysunku, ale nie jest tolerancją gwarantowaną przez producenta.

| Para elementów | Najmniejszy luz w modelu | Po odjęciu łącznej rezerwy 0,3 mm |
| --- | --- | --- |
| Przednie koło — wewnętrzna ściana | 1,553 mm | 1,253 mm |
| Przednie koło — rezerwa mocowania serwa | 1,473 mm | 1,173 mm |
| Przednie koło — korpus silnika | 1,632 mm | 1,332 mm |
| Góra rezerwy napędu — spód PCB | 1,0 mm | 0,7 mm |
| Góra PCB — tacka | 1,0 mm | 0,7 mm |
| Nominalna góra akumulatora — wewnętrzny dach | 1,7 mm | 1,4 mm |

Rezerwa 0,3 mm jest wspólnym budżetem błędu pary elementów, nie ±0,3 dla każdego.
Przy większych błędach trzeba ją zwiększyć. Margines komory ogniwa do dachu
wynosi tylko 0,7 mm; wybrzuszonego pakietu nie wolno traktować jako mieszczącego się
w tolerancji. Przewody ogniwa pozostają z boku, poza jego komorą i anteną.

Kontrola numeryczna: 31 położeń sworznia × 801 kątów × 2 koła = 49 662 stany.
Krok 0,1° i 0,05 mm; błąd pominiętego maksimum rzędu setnych mm mieści się
w przyjętym budżecie 0,3. Wyniki w `clearances.json`. Sprawdzono opony względem
wybranych nieruchomych obrysów, **nie pełną kinematykę zaczepu, orczyka i drążka**.
Tylnych kół, uchwytów i warstw dotyczy kontrola wymiarowa, nie ten test przebiegów.

## Zasilanie po zmianie silnika

Aktualna karta G90M podaje zakres do **4,0 V**. Pełny LiPo ma 4,2 V, więc nie
zatwierdzamy bezpośredniego zasilania napędu z pakietu. Propozycja: osobna szyna
silnika **3,0 V**, wydajność impulsowa przynajmniej 1 A, następnie mostek H.
Regulator, cewka/kondensatory i pomiar prądu muszą zostać uwzględnione w budżecie
PCB; sama redukcja wypełnienia PWM nie obniża amplitudy impulsów zasilania.

Stara karta M700/M705 (2008) podaje rezystancję 6 Ω: przy 3 V szacunek blokady
to 0,50 A. Z serwem 0,26 A i logiką/rezerwą 0,02 A otrzymujemy orientacyjnie
**0,78 A** jako sumę prądów gałęzi przed dokładnym bilansem regulatora.
Nie jest to gwarantowany szczyt poboru z ogniwa: sprawność przetwornicy i niskie
napięcie ogniwa mogą go zwiększyć. Tor baterii planować na co najmniej 1 A,
a bilans uzupełnić po wyborze regulatora.
Poprzednie 0,56 A nie opisuje już tego napędu. Ogniwo o deklaracji 3,75 A nadal
ma zapas, ale pomiar współczesnego M705 jest konieczny; stara karta nie jest
gwarancją parametrów dostarczonego egzemplarza. Limit 300 mA pracy ciągłej
w starej karcie nie oznacza dopuszczalnej długiej blokady.

Przełożenie 90:1 jest szybsze niż poprzednie 700:1. Ze starej prędkości
16000 obr./min przy 2 V wynika około 24000 przy 3 V, czyli około 267 obr./min
na osi i 119 mm/s dla koła Ø8,5 bez obciążenia. To orientacyjny górny punkt,
nie prędkość robocza miasta; potrzebna płynna regulacja do około 20–40 mm/s.
Sprawdzić ruszanie przy małym wypełnieniu i opory ślimaka. Wstecz realizuje
zmiana kierunku silnika przez mostek, niezależnie od samohamowności przekładni.
Nie przenosić wcześniejszego oszacowania czasu jazdy na ten silnik bez pomiaru.

## Warunki zamknięcia doboru

1. Zmierzyć G90M: całkowitą długość z przewodami, szerokość ze śrubami, położenie
   osi względem obudowy, prześwit i prąd rozruchu. Zespół ma wejść w podany układ,
   z końcem obudowy nie dalej niż X=55,7 i górą nie wyżej niż Z=11.
2. Sprawdzić serwo razem z uszami i orczykiem. Publiczna karta tekstowa podaje
   korpus, lecz rysunek wymiarowy z serwera producenta był niedostępny w tym
   sprawdzeniu. Nie traktować korpusu jako całkowitego wymiaru montażowego.
3. Na 31153 zmierzyć sworznie, końcowe kąty obu kół, drążek i skok zaczepu.
   Dopiero wtedy nadać ostateczne wymiary popychaczowi i zaczepowi TL-M02.
4. Próba ręczna całego skrętu z kołami dociśniętymi do podłoża: brak ocierania,
   co najmniej 0,5 mm przy cięgnie; brak zakleszczania i obciążania ograniczników.
5. Zmierzyć rzeczywisty promień i poślizg sztywnej tylnej osi; potem ponownie
   ocenić kompatybilność miasta. Mapa v04 pozostaje nienaruszona.

Nie wykonano testu fizycznego, projektu PCB, CAD ani eksportu do druku.
Dokument określa konkretny zestaw do weryfikacji; nie uzasadnia zakupu 30 kompletów.

## Źródła producentów

Sprawdzone 2026-12-09. Karty WWW bez numeru rewizji, z wyjątkiem wskazanych PDF.

- [G90M — kompletny napęd, napięcie i oś](https://www.sol-expert-group.de/1zu87modellbau/Motor-und-Getriebe/Aufgebaute-Getriebe/Mikro-Getriebe-1-90-mit-Motor-M705%3A%3A551.html).
- [Instrukcja G90, kwiecień 2017 — skład i rysunek](https://www.sol-expert-group.de/media/content/Produktanleitungen/G90_Getriebebausatz.pdf).
- [31153, kwiecień 2017 — rysunek osi](https://www.sol-expert-group.de/media/content/Produktanleitungen/31153_Lenkung.pdf).
- [31155 — koła i otwór piasty](https://www.sol-expert-group.de/1zu87modellbau/Lenkung-Bereifung-Kugellager/Bereifung/Raederset-fuer-1-87-PKW%3A%3A1208.html).
- [M700/M705/M710, kwiecień 2008 — karta SOL-EXPERT na serwerze Conrad](https://asset.conrad.com/media10/add/160267/c1/-/gl/000245064DS01/datasheet.pdf).
- [PA030120-01 — karta serwa](https://en.pz-servos.com/products_detail1/7.html).
- [KAVAN — drut stalowy, wariant KAV60.519.0,5](https://kavanrc.com/en/category/steel-903).
- [SOL-EXPERT 64005 — rozważana alternatywa kątowa](https://www.sol-expert-group.de/1zu87modellbau/Schnecken-und-Zahnraeder/Kegelzahnraeder-M0-2-und-M0-3/Kegelzahnrad-Satz-2-Stueck-Modul-0-2-20-Zaehne-Bohrung-1-8-2-mm%3A%3A1378.html).
- [EFLB1501S25 — zachowane źródło parametrów akumulatora z v01](https://my.spektrumrc.com/Products/Default.aspx?ProdId=EFLB1501S25).

Współrzędne, luzy, uchwyty i wyniki obliczeń są propozycją Townloop.
Nie są wymiarami zatwierdzonymi przez producentów części.
