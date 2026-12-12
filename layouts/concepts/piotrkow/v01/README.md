# Piotrków Trybunalski — dodatkowa mapa PT-01

Data: 2026-12-12. **Koncepcja do oceny, bez zatwierdzenia wymiarów i ruchu.**

Trzecia, niezależna mapa Townloop: uproszczony fragment Piotrkowa z przekazanego
zrzutu. Nie zastępuje małego miasta ani Manhattan Grid. Użytkownik dopuścił
uproszczenie; dobór obszaru, wymiarów i dodatków poniżej to propozycja asystenta.
Nie powstała aplikacja, firmware ani symulator.

## Materiały

- [Plan PNG](piotrkow-plan.png) i [edytowalny SVG](piotrkow-plan.svg).
- [Trzy trasy PNG](piotrkow-routes.png) i [SVG](piotrkow-routes.svg).
- [Współrzędne i graf koncepcyjny](network-concept.json).

SVG jest edytowalnym rysunkiem, nie szablonem wydruku 1:1. JSON opisuje węzły
i powiązania, bez torów pasów, manewrów, harmonogramu ruchu i faz świateł.
Skrypt roboczy służył wyłącznie narysowaniu mapy i kontroli jej danych.
Komponent wykonywalnej mapy w wydaniu nadal ma status `planned`.

## Co pochodzi z miasta, a co dodaliśmy

Zachowano rozpoznawalny układ ulic przy Rondzie Sulejowskim: al. Mikołaja
Kopernika, Marii Skłodowskiej-Curie, Jerozolimska, Sulejowska i Śląska.
Na północnym wschodzie: Garbarska, Bugajska i Wyzwolenia; na zachodzie:
Garncarska i Krakowskie Przedmieście; na południu: Wiślana oraz fragment Różanej.
**Garbarska i Garncarska to różne ulice, bez dopisanej drogi między nimi.**

Strawa, orientacyjne położenie Zamku Królewskiego i Mediateki oraz Stare Miasto
pomagają rozpoznać fragment miasta. R2 oznacza węzeł Sulejowska / Wyzwolenia /
Różana, R3 południowo-zachodni węzeł widoczny na zrzucie. R2/R3 są naszymi
identyfikatorami, nie nazwami własnymi rond. Wloty R3 mocno rozchylono dla
czytelności; pominięto część ulic i pośrednich połączeń z rzeczywistej mapy.

Rysunek zachowuje wybrane powiązania, **nie odległości, dokładne kąty,
granice działek ani geodezyjne obrysy budynków**. Nie ustala jednej skali
geograficznej. Niska zabudowa poza podpisanymi obiektami jest symboliczna.

Nasze dodatki, nie inwentaryzacja rzeczywistości:

- P1–P3, ich stanowiska i dojazdy;
- trzy lokalizacje sygnalizacji: Curie / Garbarska, Curie / Bugajska,
  Bugajska / Wyzwolenia;
- dwukierunkowość wszystkich zachowanych ulic poza jezdniami rond;
- uproszczenie wszystkich rond do jednego pasa i pierwszeństwo ruchu na rondzie;
- organizacja pozostałych wlotów: Kopernika ma pierwszeństwo na K,
  Jerozolimska na J, Śląska na SL, Garbarska na WG; parkingi ustępują ulicy.

To zasady **proponowanego scenariusza Townloop**. Aktualnych kierunków,
zakazów skrętu, znaków i sygnalizacji w Piotrkowie nie zweryfikowano.
Ikona sygnalizatora oznacza lokalizację sterowania, a nie równoczesne świecenie
trzech barw. Rysunek nie jest kompletnym projektem oznakowania.

## Wymiary robocze i flota

| Parametr | Propozycja |
| --- | ---: |
| Płyta | 2000 × 1600 mm, 3,2 m² |
| Obrys samochodu | 60 × 28 × 25 mm |
| Główne jezdnie / pozostałe ulice | 110 / 90 mm |
| R1: promień zewnętrzny / wyspy | 150 / 90 mm |
| R2: promień zewnętrzny / wyspy | 110 / 50 mm |
| R3: promień zewnętrzny / wyspy | 95 / 35 mm |
| Szerokość jezdni rond | 60 mm |
| Stanowisko | 40 × 72 mm |
| Alejka między dwoma rzędami | 110 mm |
| Jeden parking: 2 × 6 stanowisk | 240 × 254 mm, bez obrzeża |
| Łącznik parkingu | 80 mm, ruch naprzemienny |

**36 stanowisk dla tej samej całej floty 20–30 aut.** Narysowane 12 samochodów
to tylko przykładowe obsadzenie miejsc, nie nowa liczebność floty.
Stanowiska dają po 6 mm nominalnego luzu z każdej strony wycentrowanego auta.
Każdy parking ma wspólny wjazd/wyjazd do alejki; w łączniku i alejce manewruje
jedno auto naraz. Nie używać parkingów jako tranzytowych skrótów.

Prostokąty parkingów mieszczą się na płycie i nie przecinają głównych jezdni
z rezerwą chodnika ani Strawy. **To nie dowód wykonalności parkowania.**
Wymagają sprawdzenia cofanie, końce alejek, łuki dojazdów, obwiednie podczas
skrętu i kolejki. Nie potwierdzono przejezdności najmniejszego ronda R3.
Płyta wymaga dostępu z kilku stron lub zdejmowanych elementów; podział na
moduły pozostaje otwarty. Wielkość 2 × 1,6 m nie zmienia pierwszej makiety.

Brązowe kwadraty oznaczają ucięte ulice. Rzeczywista sieć ciągnie się dalej,
ale w tej koncepcji są to **zamknięte granice modelu**, a nie generatory aut
ani wyjazdy poza stół. Przy późniejszym trasowaniu nie kierować podróży do
tych końców bez zaprojektowania nawrotu lub obsługi terminala. Samo zatrzymanie
przed końcem nie rozwiązuje zawracania. Graf uwzględnia je tylko jako zakończenia
odcinków, bez możliwości dowolnego zawracania fizycznego auta.

## Trzy trasy A–B

A: Curie / Garbarska. B: rondo Sulejowska / Wyzwolenia (R2).

| Wariant | Przebieg w grafie | Ulice |
| --- | --- | --- |
| 1 — przez rondo | A → M → R1 → R2 | Curie, Rondo Sulejowskie, Sulejowska |
| 2 — środkowy | A → M → WB → R2 | Curie, Bugajska, Wyzwolenia |
| 3 — północny | A → WG → WB → R2 | Garbarska, Wyzwolenia |

Zator na dojeździe M → R1 może przemawiać za trasą 2 lub 3. Nie przypisujemy
jeszcze rzeczywistych kilometrów ani czasów i **nie ogłaszamy, która jest
najkrótsza lub najszybsza**. Długości na rozciągniętym schemacie nie są długościami
w mieście. Przed symulacją trzeba osobno ustalić metry wirtualne, czas jazdy
i oczekiwania. Nie wszystkie objazdy są niezależne: 2 i 3 dzielą WB → R2,
a wszystkie kończą się w R2. Zator na wspólnym końcu może dotknąć wszystkich.

Ronda są pojedynczymi węzłami grafu. Kolorowe linie urywają się przy ich
obwodzie: nie prowadzą samochodu przez wyspę. Przerywany obrys wskazuje
uczestnictwo ronda w trasie, nie dokładny tor przejazdu.

Kontrola statyczna: 20 węzłów, 23 dwukierunkowe odcinki; osiągalność wszystkich
400 uporządkowanych par węzłów w abstrakcyjnym grafie, poprawność trzech tras,
36 stanowisk, trzy przecięcia rzeki z drogami pokazane jako przeprawy.
Nie wykonano symulacji, kontroli pasów, zakazów skrętu ani obwiedni samochodu.

## Źródła i ograniczenia

1. Zrzut mapy przekazany przez użytkownika 2026-12-12: orientacyjny układ
   ulic, rzeki i punktów charakterystycznych. Nie włączamy zrzutu, logo ani
   danych firm do repozytorium; rysunek jest samodzielnym schematem.
2. [BIP Piotrkowa — opis projektu rozbudowy Ronda Sulejowskiego, 2015](https://www.bip.piotrkow.pl/upload/2015100509423242men4vgkc7x.pdf),
   sekcje 2–4: nazwa ronda i pięć powiązanych ulic. Dokument historyczny,
   nie źródło potwierdzające bieżącą organizację ruchu. Nie kopiujemy jego
   wymiarów i technicznego projektu skrzyżowania do makiety.

Następny krok: ocena rozpoznawalności i zakresu przez użytkownika, potem
dopracowanie przejazdów, terminali i parkingów pod zmierzony prototyp auta.
