# Townloop TR-01 — miasteczko, najpierw drogi

Data: 2026-12-12. **Nowa koncepcja do oceny użytkownika, nie projekt wykonawczy.**

Użytkownik zlecił zebranie doświadczeń z trzech wcześniejszych map i stworzenie
pełniejszego miasteczka z nieregularnymi ulicami, rondami, światłami,
pierwszeństwem i ruchem jednokierunkowym. Obecny etap obejmuje **wyłącznie drogi
i wolny teren pod kolejne warstwy**. Nie rozmieszczamy budynków, parkingów,
wjazdów, przejść ani samochodów. Starsze mapy pozostają bez zmian.

## Materiały

- [Plan dróg i organizacji ruchu — PNG](town-roads-plan.png), [SVG](town-roads-plan.svg).
- [Rezerwy terenu — PNG](town-roads-reserves.png), [SVG](town-roads-reserves.svg).
- [Osie Béziera, kierunki, węzły i kontrola — JSON](network-concept.json).

To statyczne materiały projektowe, bez aplikacji i firmware. JSON nie jest
wykonywalną mapą: nie definiuje torów pasów, skrętów, faz świateł ani urządzeń.
SVG jest edytowalnym rysunkiem, nie szablonem wydruku 1:1.

## Co wykorzystujemy z poprzednich map

| Doświadczenie | Zastosowanie tutaj |
| --- | --- |
| Pierwsza mapa: dojazdy i manewry zabierają realną powierzchnię | Zostawiamy mierzalne rezerwy terenu; nie wypełniamy ich jeszcze obiektami |
| Siatka Manhattan: objazd musi istnieć także przy respektowaniu kierunków | Trzy oddzielne korytarze zachód–wschód i kontrola skierowanego grafu |
| Piotrków: czytelny układ tworzą różne kąty wlotów, ronda i hierarchia ulic | Łagodnie wygięte ulice, ukośne skrzyżowania, T/Y i trzy ronda |
| Piotrków: ucięte ulice wymagają obsługi terminali | Sieć zamknięta na płycie, bez wyjazdów poza makietę i ślepych końców |
| Większe auto zmienia potrzebne miejsce | Odniesienie do 60 × 28 × 25 mm; brak przenoszenia wyników dla starego auta 45 mm |

Kształty nie mają tworzyć przypadkowych zawijasów. Główna aleja prowadzi przez
centrum, ulice zewnętrzne dają objazdy, lokalne łączniki obsługują przyszłe
osiedla. Nazwy ulic są robocze i fikcyjne. „Rynek” jest nazwą ulicy,
nie narysowanym placem ani zatwierdzoną lokalizacją zabudowy.

## Rozmiar i geometria — propozycja asystenta

| Parametr | Wartość robocza |
| --- | ---: |
| Płyta | **2400 × 1800 mm**, 4,32 m² |
| Auto odniesienia | 60 × 28 × 25 mm |
| Główne ulice dwukierunkowe | 110 mm, dwa pasy |
| Lokalne ulice dwukierunkowe | 100 mm, dwa pasy |
| Jednokierunkowe łączniki | 70 mm, jeden pas |
| R1: promień zewnętrzny / wyspy | 140 / 75 mm |
| R2: promień zewnętrzny / wyspy | 150 / 85 mm |
| R3: promień zewnętrzny / wyspy | 145 / 80 mm |
| Jezdnie rond | 65 mm, jeden pas |
| Rezerwa przy jezdni | 15 mm z każdej strony |
| Rezerwa skrzyżowania ze światłami / pierwszeństwem | koło R105 / R85 mm |

Rozmiar jest propozycją, nie zatwierdzonym powiększeniem fizycznej makiety.
Przy szerokości 1,8 m będzie potrzebny dostęp z kilku stron lub zdejmowane
części. Podział na moduły jest otwarty. Nie da się po prostu zmniejszyć całego
rysunku do 1 × 1 m przy zachowaniu tego samego auta i szerokości jezdni.

Każdy z 24 odcinków ma sześcienną krzywą Béziera. W JSON zapisano końce,
dwa punkty sterujące, szerokość i kierunek. Łuki są gładkie na odcinkach,
natomiast **połączenia pasów i łuki skrętów w węzłach wymagają zaprojektowania**.
Kół rezerwy skrzyżowań nie należy interpretować jako gotowych jezdni kolistych.
Szary pas przy jezdni jest rezerwą, nie gotowym projektem chodnika.

## Organizacja ruchu

**15 węzłów grafu: 11 rzeczywistych skrzyżowań i 4 pomocnicze punkty łuków.**
Punkty B3, B4, B6 i B7 nie są dodatkowymi skrzyżowaniami.

| Rodzaj | Węzły | Zasada |
| --- | --- | --- |
| 3 ronda | R1, R2, R3 | Ruch przeciwnie do wskazówek zegara; wszystkie wloty ustępują ruchowi na rondzie |
| 5 skrzyżowań ze światłami | J2, J9, J10, J11, J5 | Sygnalizacja obejmuje wszystkie kolidujące relacje; fazy i czasy do zaprojektowania |
| Pierwszeństwo Północnej | J1 | R1–J1–J2; STOP na Osiedlowej od J8 |
| Pierwszeństwo al. Miejskiej | J8 | R1–J8–J9; STOP na obu wlotach Osiedlowej od J1 i J12 |
| Pierwszeństwo na łuku Osiedlowa–Ogrodowa | J12 | J8–J12–J11; STOP na Krótkiej od R1 |

Łącznie **cztery wloty STOP na trzech skrzyżowaniach**. Symbole umieszczono przy
konkretnych wlotach. Żółty romb wskazuje węzeł z pierwszeństwem, a tabela określa
jego przebieg. To koncepcyjna organizacja ruchu Townloop, nie kompletny projekt
znaków drogowych. Sygnalizator pokazuje lokalizację sterowania, nie aktualny stan.
Nie rozstrzygnięto jeszcze zasad przy wyłączonych światłach ani relacji pieszych.

| Ulica jednokierunkowa | Kierunek |
| --- | --- |
| Krótka | R1 → J12 |
| Ogrodowa | J12 → J11 |
| Rynek | J9 → J11 |
| Rzemieślnicza | R2 → R3 |

Pozostałe odcinki są dwukierunkowe. Żółte strzałki na rysunku pokazują kierunki
jednokierunkowe; białe strzałki na rondach pokazują ruch okrężny. Nie ma ślepych
końców ani ulic wychodzących poza płytę. Powroty z ulic jednokierunkowych
prowadzą innymi ulicami, bez konieczności zawracania na ich pasie.

## Objazdy

Trzy korytarze między R1 i R2, bez wspólnych odcinków ani węzłów pośrednich:

1. Centrum: R1 → J8 → J9 → J10 → R2.
2. Północ: R1 → J1 → J2 → B3 → R2.
3. Południe: R1 → B7 → B6 → J5 → B4 → R2.

To możliwości trasowania, **nie ranking najkrótszej i najszybszej drogi**.
Nie przypisano jeszcze metrów wirtualnych, prędkości i opóźnień. Długość na
płycie nie jest automatycznie odległością wirtualnego miasta. Ronda i skrzyżowania
są abstrakcyjnymi węzłami, a nie przejazdami przez ich środek.

Po zamknięciu każdego pojedynczego odcinka z osobna graf pozostaje silnie
spójny. Dla ulic dwukierunkowych test usuwa oba kierunki tego odcinka.
To nie obejmuje jednoczesnych blokad, zamknięcia całego ronda, położenia auta
wewnątrz blokowanego odcinka ani fizycznej możliwości zmiany pasa/trasy.

## Miejsce między drogami

Z01–Z10 to **obszary rezerwy**, a nie gotowe działki budowlane. Łącznie około
**1,13 m²** wewnątrz sieci po odjęciu jezdni, pasa 15 mm przy nich oraz rezerw
węzłów. Nie doliczamy zewnętrznego pasa między siecią a krawędzią płyty.
Nie każdy metr wolnego terenu nadaje się pod zabudowę: liczy się też kształt
i przyszły dostęp. Z05 i Z10 są małymi klinami, sensowniejszymi pod zieleń.

W sześciu obszarach znaleziono całkowicie wolne prostokąty. Trzy mają przynajmniej
240 × 254 mm: Z01 — 240 × 254, Z02 i Z09 — 260 × 260. Z07 mieści 240 × 220,
Z06 i Z08 po 180 × 180 mm. Rysunek rezerw pokazuje te prostokąty przerywaną linią.
Pozostałe obszary mają nieregularny wolny teren; brak ramki nie oznacza braku miejsca.

240 × 254 mm odpowiada nominalnemu obrysowi wcześniejszej koncepcji 12 stanowisk
z alejką. **Nie oznacza to zaprojektowania tutaj 36 miejsc**: nie dodano dojazdów,
obrzeży, miejsca przy końcach alejki ani obwiedni manewrów. Docelowe zaparkowanie
całej floty 20–30 aut pozostaje wymaganiem następnego etapu. Nie zwiększamy floty.

Najpierw oceniamy drogi. Później przypiszemy funkcje większym obszarom, dobierzemy
wjazdy poza strefami kolejek i dopiero rozrysujemy parkingi oraz budynki.

## Co sprawdzono, a czego jeszcze nie

- Wszystkie **225 uporządkowanych par węzłów** są osiągalne przy zadanych kierunkach.
- **24 z 24** pojedynczych zamknięć odcinka zachowują tę osiągalność.
- Osie nie przecinają się przypadkowo poza wspólnymi węzłami; na rondach
  ich abstrakcyjne końce mieszczą się we wspólnej strefie węzła.
- Jezdnie, ronda i ich pasy rezerwy mieszczą się na płycie.
- Obrysy jezdni nie nakładają się poza strefami wspólnych węzłów: w tej
  kontroli R150 mm dla zwykłego skrzyżowania i zewnętrzny promień ronda + 30 mm.
  Kontrola nie ocenia jeszcze poprawności połączeń pasów wewnątrz tych stref.
- Wolne obszary i wskazane prostokąty nie przecinają zarezerwowanego terenu dróg.
- Próbkowanie 1001 pozycji na każdej krzywej daje najmniejszy promień osi
  odcinka około **106,4 mm**. To kontrola krzywych, nie gwarantowane minimum
  analityczne ani promień toru koła. Nie obejmuje przejść między odcinkami,
  skrętów na skrzyżowaniach i jazdy po rondach.

Nie wykonano testów obwiedni auta, parkowania, kinematyki, przepustowości,
kolejek, sygnalizacji ani sprzętu. Na obecnym etapie nie można zatwierdzić
fizycznej przejezdności na podstawie samego rysunku.

Następny krok: poprawki użytkownika do sieci, następnie geometria wlotów,
tory i rezerwy kolejek; dopiero potem parcele, dojazdy i miejsca postojowe.
Komponent mapy wykonywalnej w wydaniu nadal ma status `planned`.
