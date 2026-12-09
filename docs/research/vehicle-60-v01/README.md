# Samochód 60 × 28 × 25 mm — rozmieszczenie v01

Data: 2026-12-09. Jednostki: mm. Status: koncepcja montażowa, nie projekt produkcyjny.

**Wniosek:** znaleziono akumulator o odpowiednich nominalnych wymiarach i wydajności
prądowej. Warstwowy układ mieści obrysy katalogowe napędu, serwa i akumulatora
oraz rezerwę na własną elektronikę. Nie potwierdzono jeszcze kompletnej mechaniki,
mocowań, połączeń ani rzeczywistego montażu.

Użytkownik wybrał napęd i aktywny skręt w każdym aucie. Poniższe części i ich
rozmieszczenie są propozycją asystenta. Nie zmieniono mapy ani nie rozpoczęto
programowania. Poprzednie sprawdzenie mapy dotyczy auta 45 × 22 mm; nie przenosi
się na większy samochód. W szczególności długość 60 mm zajmuje całą długość
obecnego stanowiska 60 mm, bez zapasu na postój.

![Rozmieszczenie warstw i przekrój](vehicle-layout.png)

## Układ i współrzędne

Początek: środek szerokości przedniego zderzaka na poziomie podłoża.
X rośnie ku tyłowi, Y w poprzek auta, Z w górę. Obrys: X=0…60,
Y=−14…14, Z=0…25. To obrys obejmujący również koła. Robocza ścianka nadwozia
0,8 mm; podłoga Z=1…1,8, z wycięciami na koła i mechanikę. Prześwit 1 mm.
Technologia druku i rzeczywiste tolerancje nie są jeszcze wybrane.

| Element / zarezerwowana przestrzeń | X | Y | Z | Znaczenie |
| --- | --- | --- | --- | --- |
| Serwo, nominalny korpus | 3…9,2 | −6,75…6,75 | 5,5…21,5 | Obrócone w planie, wyjście w dół |
| Serwo z rezerwą na mocowanie | 2…10,2 | −8…8 | 5,2…22,5 | Uszy i orczyk trzeba zmierzyć |
| Orczyk, cięgno, zwrotnice | 2…20 | −8…8 | 2…5,5 | Strefa projektowa; końcówki dochodzą do kół |
| Silnik z przekładnią planetarną, korpus | 22,5…43,5 | −3…3 | 2…8 | Wał w kierunku tylnej osi |
| Mocowanie silnika | 22…44 | −4…4 | 1,8…8,5 | Rezerwa, nie gotowy uchwyt |
| Przekładnia kątowa, wał i sprzęgło | 43,5…52,2 | −4,5…4,5 | 2…9,3 | Zespół nie jest jeszcze dobrany |
| Własna płytka z podzespołami | 11…44 | −11,5…11,5 | 10,5…13,5 | Budżet 33 × 23 × 3; PCB 0,6 mm |
| Tacka pod ogniwem | 20…59 | −7,1…7,1 | 14…14,5 | Do opracowania mocowanie |
| Akumulator, nominalny obrys | 20,75…58,25 | −6,1…6,1 | 15…20,5 | EFLB1501S25, wtyk ku przodowi |
| Komora akumulatora | 20…59 | −7,1…7,1 | 14,5…22 | 39 × 14,2 × 7,5 |
| Wtyk współpracujący i wyjście przewodów | 14…20 | −3…3 | 14,5…20,5 | Rezerwa 6 × 6 × 6; do pomiaru |
| Korytarz przewodów | 20…56 | −12,5…−8 | 14…22 | Obok ogniwa, nad elektroniką |
| Rezerwa dla anteny i jej otoczenia | 11…19,5 | 4…13,2 | 10,5…24,2 | Bez ogniwa i wiązki; dokładny keepout wg producenta |

Współrzędne opisują obrysy i rezerwy, nie powierzchnie do frezowania lub druku.
Nakładanie się stref współpracujących części (np. silnik–sprzęgło i serwo–orczyk)
jest zamierzone. Korpus silnika jest walcem; na rzutach pokazano prostokątny obrys.
Rzut boczny jest projekcją wszystkich warstw, nie przekrojem materiałowym CAD.

Koła: roboczo Ø10 × 2,5, rozstaw środków 18 mm, środki na Z=5.
Przednia oś X=16, tylna X=48: rozstaw osi 32 mm, zwisy 16 i 12 mm.
Przy celu R55 dla środka tylnej osi idealny Ackermann wymaga około 34,8°
na wewnętrznym i 26,6° na zewnętrznym kole. Przy osi skrętu w środku koła
obrys skręcanego koła sięga około |Y|=12,88 mm; do zewnętrznego obrysu zostaje
1,12 mm, a do ścianki 0,8 mm około 0,32 mm. To ciasne: potrzebne otwarte nadkole,
pomiar zwrotnicy i kontrola ugięć. Nie zatwierdza to rzeczywistego R55.

Płytka znajduje się 0,5 mm nad nominalną górą przedniego koła. Od jej górnej
powierzchni z elementami do tacki zostaje 0,5 mm. Nad komorą ogniwa jest 2,2 mm
do wewnętrznego dachu. Brak zawieszenia w pierwszej propozycji.
Nie zakładać, że dowolny kształt karoserii wypełnia prostokąt 60 × 28 × 25:
przód musi pomieścić wysokie serwo, a dach długi akumulator.

## Kandydaci na części

| Część | Liczba | Parametry istotne dla tej koncepcji | Stan doboru |
| --- | --- | --- | --- |
| E-flite EFLB1501S25 | 1 | LiPo 1S, 150 mAh, 3,7 V, 25C; 37,5 × 12,2 × 5,5 mm; 4,15 g | Preferowany kandydat |
| Pololu 2359 | 1 | 700:1, korpus Ø6 × 21; wał D Ø2; 3–6 V | Kandydat, wymaga przekładni do koła |
| Pingzheng PA030120-01 | 1 | 13,5 × 6,2 × 16; 2,8–4,2 V; PWM | Kandydat; sprawdzić pełny rysunek i mocowania |
| u-blox ANNA-B112 | 1 | MCU + radio, moduł 6,5 × 6,5 × 1,2 | Kandydat do własnej PCB, nie płytka Arduino |
| TI DRV8837 | 1 | Mostek H, WSON 2 × 2; osobne VM i VCC | Kandydat do własnej PCB |
| Regulator logiki 3,0 V | 1 | Rezerwa na regulator i kondensatory | Dokładny wariant otwarty |
| Zabezpieczenie LiPo + tranzystory + wyłącznik | 1 zestaw | Np. rodzina BQ2970, progi i FET-y do doboru | Budżet na PCB; nie gotowy układ |
| Koła, zwrotnice, cięgno, łożyskowanie, przekładnia kątowa | 1 zestaw | Według powyższych rezerw | Nie jest kompletną listą zakupów |

Podzespoły elektroniczne wymagają własnej płytki; samo zsumowanie powierzchni
obudów nie dowodzi poprawnego routingu, chłodzenia ani pracy radia. Na płytce
trzeba także zmieścić odsprzęganie, pomiar napięcia, wyłączanie serwa, złącza/pady
serwisowe, ewentualny translator PWM i ochronę wejścia zasilania.

Napęd proponuję wzdłużny, z przekładnią kątową przy tylnej osi. Dla pierwszego
prototypu jedno tylne koło może być napędzane, a drugie obracać się swobodnie:
unika to sztywnego związania obu kół i tarcia przy skręcie, ale wymaga sprawdzenia
trakcji i asymetrii prowadzenia. To propozycja, nie zatwierdzona konstrukcja.
Dobór pary kół zębatych, ich piast, sprzęgła i łożyskowania pozostaje warunkiem
wykonalności. Nie ma jeszcze dowodu, że cały ten zespół zmieści się w rezerwie.

700:1 zastępuje rozważane wcześniej 136:1: przy 6 V ma 90 obr./min bez obciążenia;
dla 3–4,2 V szacunek liniowy daje około 45–63 obr./min. Przy kołach Ø10 i dalszym
przełożeniu 1:1 odpowiada to 24–33 mm/s bez obciążenia. Rzeczywista prędkość
będzie niższa; sprawdzić płynny start i opory przekładni.

## Akumulator — pasuje katalogowo i prądowo

Producent podaje dla EFLB1501S25 ciągły prąd **3,75 A**. Nie mylić tego pakietu
z ogniwem TinyCircuits 70 mAh o limicie 70 mA z wcześniejszego raportu.
Horizon Hobby ma aktywną ofertę EFLB1501S25; w chwili sprawdzenia produkt był
oznaczony jako dostępny. Nie potwierdzono dostawy do Polski ani nie zamawiano części.

| Składnik obciążenia | Wstępny przypadek szczytowy |
| --- | --- |
| Silnik zablokowany przy 4,2 V | około 280 mA: 400 mA przy 6 V × 4,2/6 |
| Serwo zablokowane | 260 mA: górna wartość deklarowanych 250 ±10 mA |
| Logika, radio i straty | 20 mA rezerwy, do pomiaru |
| Razem | około 560 mA; projektowy budżet impulsu co najmniej 0,6 A |

To szacunek, nie pomiar rozruchu. Deklaracja pakietu daje ponad sześciokrotny
zapas względem 0,6 A, lecz styki, przewody i zabezpieczenie także muszą przenieść
ten prąd. Planować tor zasilania o obciążalności co najmniej 1 A, a progi ochrony
dobrać po pomiarze impulsów. Blokada silnika/serwa nie jest dopuszczalnym stanem
ciągłym; ograniczenie prądu i czasu musi chronić napęd, nie tylko akumulator.

Wymiary producenta są nominalne. Nie znaleziono gwarantowanych tolerancji
maksymalnych ani rysunku całego zestawu ze współpracującym wtykiem. Komora
39 × 14,2 × 7,5 i osobna rezerwa złącza są założeniem montażowym do sprawdzenia
na egzemplarzu. Pakiet ma oznaczenie Ultra Micro / PH 1.25 w aktualnej ofercie;
zamówić pasujące złącze według konkretnego pakietu i sprawdzić polaryzację.
Nie traktować go jako zwykłego JST-PH 2,0 mm. Nie dociskać miękkiej saszetki
śrubą; mocować przez tackę i łagodne podparcie. Zapas wymiarowy nie jest zgodą
na używanie spuchniętego ogniwa.

Przy założonym średnim poborze 80–180 mA i wykorzystaniu 80% pojemności
szacowany czas jazdy wynosi **40–90 minut**: 0,8 × 150 / I × 60.
Przy 200 mA byłoby 36 minut. Pobór zależy od nawierzchni, serwa i postojów;
nie jest to deklaracja osiągów. Parkowanie z zasilonym serwem również pobiera prąd.

Propozycja pierwszego prototypu: ogniwo wyjmowane od góry, ładowane poza autem
ładowarką dla LiPo 1S 4,2 V CC/CV, roboczo 150 mA (1C), po sprawdzeniu instrukcji
konkretnego pakietu i ładowarki. Nie potrzeba wtedy złącza USB ani ładowarki
pokładowej. Zabezpieczenie przed nadmiernym rozładowaniem i zwarciem pozostaje
w aucie: nie potwierdzono, że pakiet ma własną elektronikę ochronną.

## Połączenia funkcjonalne i otwarte interfejsy

Pakiet → zabezpieczenie/wyłącznik → mostek H → silnik.
Z chronionego pakietu osobna załączana gałąź do serwa; druga przez regulator
3,0 V do logiki/radia i VCC mostka. Wspólna masa, odsprzęganie przy obciążeniach.
ANNA-B112 nie może otrzymać bezpośrednio 4,2 V. DRV8837 przy VCC=3,0 V współpracuje
z logiką tego napięcia; poziom wejściowy PWM serwa trzeba potwierdzić pomiarem
lub dokumentacją przed rezygnacją z translatora. Zasilanie napędów jest zgodne
zakresowo z 1S w użytecznym zakresie około 3,0–4,2 V; próg zatrzymania pojazdu
ustalić z pomiaru spadków napięcia, ponad awaryjnym progiem ochrony ogniwa.
Utrzymanie stabilnych 3,0 V przy ogniwie około 3,0 V wymaga przetwornicy
buck-boost albo wcześniejszego zakończenia jazdy z zapasem na dropout LDO.
Dokładny regulator i próg zakończenia jazdy pozostają do doboru.

To schemat blokowy, nie netlista ani pinout gotowej płytki. Lokalizacja auta
pozostaje otwarta; ten wariant rezerwuje elektronikę sterowania i radia,
zakładając pomiar pozycji z zewnątrz. Czujniki pokładowe wymagają ponownego
sprawdzenia miejsca i bilansu prądowego. Nie ustalono jeszcze protokołu.

## Co sprawdzono, a co wymaga próby

- Sprawdzono arytmetycznie warstwy, nominalne obrysy, luzy i idealną obwiednię
  kół przy powyższych osiach. Parametry i wyniki zapisano w `dimensions.json`.
- Nie wykonano CAD mechanizmu, projektu PCB, testu fizycznego ani wydruku.
- Następny krok: jeden komplet napędu, serwa, ogniwa i złącza. Pomiar suwmiarką
  z przewodami, uszami i orczykiem; makieta montażowa podwozia bez elektroniki.
- Następnie dobrać przekładnię kątową i zwrotnice; sprawdzić pełen skręt,
  cofanie, brak ocierania, dostęp do ogniwa oraz montaż i demontaż.
- Na stole zmierzyć prąd startu i krótkiej blokady, spadki napięcia, siłę skrętu,
  rzeczywisty promień, temperaturę i czas działania. Nie utrzymywać blokady.
- Dopiero po tych wynikach zatwierdzać gabaryty auta i wracać do kontroli mapy.

## Źródła

Sprawdzone 2026-12-09. Karty WWW bez podanej rewizji, chyba że zaznaczono inaczej.

1. [Spektrum — EFLB1501S25, wymiary i prąd ciągły](https://my.spektrumrc.com/Products/Default.aspx?ProdId=EFLB1501S25).
2. [Horizon Hobby — aktualna oferta i oznaczenie złącza](https://www.horizonhobby.com/product/3.7v-150mah-1s-25c-lipo-battery-ph-1.25-ultra-micro/EFLB1501S25.html).
3. [Pololu 2359 — wymiary, napięcie, prąd, ograniczenia obciążenia](https://www.pololu.com/product/2359).
4. [Pingzheng PA030120-01 — parametry serwa](https://en.pz-servos.com/products_detail1/7.html).
5. [u-blox ANNA-B112](https://www.u-blox.com/en/product/anna-b112-module) — dane z wcześniejszego przeglądu; ponowne otwarcie strony w tym sprawdzeniu niedostępne.
6. [TI DRV8837, dokumentacja Rev. F](https://www.ti.com/product/DRV8837).
7. [TI BQ2970 — rodzina zabezpieczeń ogniwa](https://www.ti.com/product/BQ2970).

Źródłowe wymiary nie obejmują naszych rezerw. Obliczenia, rozmieszczenie,
czas działania i konstrukcja podwozia są propozycjami Townloop.
