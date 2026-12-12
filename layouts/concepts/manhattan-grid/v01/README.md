# Manhattan Grid — dodatkowa mapa MG-01

Data: 2026-12-12. Status: koncepcja do wspólnego poprawiania.

To **druga, niezależna makieta**, nie następca ani zamiennik małego miasta.
Pierwsze warianty `layouts/concepts/v01`–`v04` pozostają bez zmian. Inspiracją
jest prostokątna siatka ulic NYC; nie odwzorowujemy konkretnej dzielnicy,
rzeczywistych odległości ani amerykańskich przepisów. Zabudowa pozostaje niska.

## Materiały

- [Mapa — PNG](manhattan-grid-plan.png) i [edytowalny SVG](manhattan-grid-plan.svg).
- [Porównanie tras — PNG](manhattan-grid-routes.png) i [SVG](manhattan-grid-routes.svg).
- [Parametry, skierowany graf i scenariusz — JSON](network-concept.json).

PNG/SVG są statycznymi rysunkami. SVG zachowuje proporcje, ale nie jest szablonem
do wydruku 1:1. JSON opisuje projekt i kontrolę topologii, nie gotową mapę
wykonywalną dla symulatora: nie zawiera torów pasów, łuków ani faz sygnalizacji.
Skrypty robocze służyły wyłącznie narysowaniu mapy i obliczeniu tras; nie powstała
aplikacja, firmware ani symulator.

## Wymiary i układ

Propozycja asystenta: płyta **1800 × 1800 mm**, czyli 3,24 m². To świadome,
wyraźne powiększenie względem 1 × 1 m. Pięć osi ulic w obu kierunkach daje
16 kwartałów i miejsce na kolejki przy zachowaniu samochodów 60 × 28 mm.
Mniejszy wariant wymagałby ograniczenia siatki lub ciaśniejszej geometrii.
Nie zatwierdzono konstrukcji płyty ani podziału na moduły; przy tej szerokości
potrzebny będzie dostęp serwisowy z kilku stron lub zdejmowane kwartały.

| Parametr | Wartość robocza |
| --- | ---: |
| Osie ulic, od zachodu i od południa | 180, 540, 900, 1260, 1620 mm |
| Odstęp osi / długość odcinka grafu | 360 mm |
| Wewnętrzna jezdnia jednokierunkowa | 70 mm, jeden pas |
| Obwodnica dwukierunkowa | 110 mm, dwa pasy po 55 mm |
| Rezerwa powierzchni w węźle | 140 × 140 mm |
| Chodnik przy jezdni | orientacyjnie 12 mm |
| Stanowisko parkingowe | 72 × 40 mm |
| Alejka manewrowa | 110 mm |
| Łącznik parkingu z ulicą | 70 mm, jednokierunkowy |

Kwadratowe poszerzenia na rysunku są rezerwami, nie zaprojektowanymi łukami.
Podane szerokości są propozycją dla auta 60 × 28 × 25, nie dowodem przejezdności.
Przed zatwierdzeniem fizycznym trzeba sprawdzić narożniki obwodnicy, skręty,
zwisy auta, znaki, przejścia, kolejki i pełne manewry parkingowe.

## Kierunki i organizacja skrzyżowań

Węzeł B2 oznacza przecięcie alei B i ulicy 2. Północ jest na górze rysunku.

- Aleje B i D: północ; aleja C: południe.
- Ulice 2 i 4: wschód; ulica 3: zachód.
- Aleje A i E oraz ulice 1 i 5 tworzą dwukierunkową obwodnicę.
- Brak wyjazdów poza płytę i ślepych końców głównej sieci.

Jest **25 węzłów: 21 skrzyżowań i 4 narożniki obwodnicy**. Węzły nie obejmują
12 dodatkowych połączeń parkingowych pośrodku odcinków.

| Sterowanie | Węzły | Zasada |
| --- | --- | --- |
| 8 sygnalizacji | B2, C2, D2, B3, D3, B4, C4, D4 | Dwie grupy kierunków; szczegółowe fazy do zaprojektowania |
| 6 skrzyżowań ze STOP | B5, D5, C1, E2, E4, A3 | STOP tylko na kończącym się wlocie jednokierunkowym; obwodnica ma pierwszeństwo |
| 1 skrzyżowanie z ustąpieniem | C3 | Aleja C ma pierwszeństwo, ulica 3 ustępuje |
| 6 pozostałych skrzyżowań | A2, A4, E3, B1, D1, C5 | Pierwszeństwo obwodnicy; wewnętrzna ulica jest tu wylotem |
| 4 narożniki | A1, E1, A5, E5 | Zakręty obwodnicy, nie osobne skrzyżowania |

Ikona sygnalizatora oznacza lokalizację sterowania, a nie aktualny stan świateł.
Rysunek nie pokazuje każdego fizycznego sygnalizatora. Przed symulacją określić
grupy wlotów, czasy opróżnienia skrzyżowania, fazy dla przejść i zasady skrętu.
Nie wjeżdżać na skrzyżowanie, jeśli za nim nie ma wolnego miejsca.

Znaki na rysunku są oznaczeniami koncepcyjnymi Townloop, nie kompletnym projektem
organizacji ruchu według prawa konkretnego kraju. S w ośmiokącie oznacza STOP.
Poza sześcioma STOP na skrzyżowaniach są osobne STOP na wyjazdach parkingowych.

## Parking i flota

Sześć parkingów po sześć niezależnych stanowisk: **36 miejsc dla całej floty
20–30 aut**, bez zwiększenia liczby samochodów. P1/P2 obsługują osiedle,
P3 pracę, P4 sklepy, P5 szpital, P6 policję. Proponowany podział: 30 miejsc
ogólnych i 6 przy policji z możliwością rezerwacji dla służb; liczba aut służbowych
pozostaje otwarta. Na obrazku pokazano tylko część zaparkowanych samochodów.

Wjazd do każdego parkingu od zachodu, przejazd alejką na wschód, wyjazd ze STOP.
Wjazd od ulicy przecina chodnik: później potrzebna kontrola konfliktu z pieszymi.
Pasy główne mają pierwszeństwo przed wyjeżdżającymi. Nie używać parkingów jako
tranzytowych skrótów; ich połączenia nie są krawędziami przykładowego grafu A–B.
Obydwa końce każdego łącznika leżą na przejezdnej ulicy; skręty do nich jeszcze
nie zostały sprawdzone obwiednią samochodu.

Stanowisko daje nominalnie 6 mm na każdą stronę auta w obu osiach, gdy auto stoi
centralnie. To kontrola prostokątów, nie test parkowania. Alejka wymaga cofania;
na początek jeden manewr na parkingu naraz. Nie zastawiać przejazdu podczas postoju.

## Przykład: 1 km przez korek albo 1,5 km objazdem

Punkty scenariusza: A=A2, B=E2. Nie są dodatkowymi węzłami parkingowymi.
Jeden odcinek grafu ma **umowne 250 m**, mimo że fizycznie osie dzieli 360 mm.
To niezależna miara świata symulacji, nie skala modelarska samochodów/budynków.
Nie utożsamiać sekund tego przykładu z czasem rzeczywistym przejazdu samochodzika.

| Trasa | Przebieg | Odległość umowna | Czas bez korka | Czas przy zadanym korku |
| --- | --- | ---: | ---: | ---: |
| Najkrótsza | A2–B2–C2–D2–E2 | 1000 m | 2:28 | 5:28 |
| Objazd południowy | A2–A1–B1–C1–D1–E1–E2 | 1500 m | 3:00 | 3:00 |
| Alternatywa północna | A2–A3–A4–B4–C4–D4–E4–E3–E2 | 2000 m | 4:28 | 4:28 |

Jawne założenia obliczenia: każdy odcinek 30 s jazdy; dodatkowo 8 s przy
wjeździe do węzła sygnalizowanego, 4 s na podporządkowanym wlocie STOP,
3 s na podporządkowanym wlocie C3. Wjazd główną obwodnicą nie dolicza STOP.
Oczekiwanie obejmuje też obsługę wlotu do końcowego węzła E2.
Na krawędzi C2→D2 dodajemy **180 s zatoru**. Pozostałe dodatkowe opóźnienia
wynoszą zero. Czasy są sztucznym, statycznym scenariuszem, nie pomiarami ruchu.

Najkrótsza: 4 × 30 + 3 × 8 + 4 + 180 = **328 s**.
Objazd: 6 × 30 = **180 s**. Zysk 148 s, kosztem dodatkowych 500 m.
Bez zatoru najkrótsza znów wygrywa: 148 s wobec 180 s. W tym przykładzie
objazd staje się korzystniejszy po przekroczeniu 32 s dodatkowego opóźnienia
krótkiej trasy. To próg scenariusza, nie uniwersalny próg zmiany trasy.

## Kontrola i następny krok

Sprawdzono graf 25 węzłów / 56 skierowanych krawędzi: wszystkie 625 uporządkowanych
par węzłów są osiągalne (w tym 25 par do samego siebie). Trasy respektują kierunki.
Obliczenie najkrótszej minimalizuje długość, a najszybszej sumę zadanych czasów.
Najkrótsza bez korka i najszybsza z korkiem dały powyższe wyniki; po całkowitym
usunięciu krawędzi C2→D2 nadal istnieje objazd. Nie zakładano konkretnej orientacji
auta na starcie; graf nie rozstrzyga pasów i manewrów.

Nie uruchomiono symulacji ruchu ani kontroli obwiedni. Trzeba będzie osobno
sprawdzić także przepustowość, przepełnienie kolejek i blokowanie skrzyżowań.
30 aut nie zapełni całej sieci: lokalne korki wywołamy skupieniem wyjazdów,
czasem czerwonego lub czasowym zamknięciem odcinka, bez dodawania aut do floty.

Po dopracowaniu mapy: wyznaczyć tory i skręty, powiązać parkingi z grafem,
zaprojektować fazy ośmiu sygnalizacji. Dopiero potem implementować ruch i
aktualizowany koszt czasu. Przeliczać trasę przed skrzyżowaniem, respektować
świeżość danych i minimalną korzyść zmiany; nie zawracać na pasie ani nie
przełączać wszystkich aut bez końca między tymi samymi objazdami.
