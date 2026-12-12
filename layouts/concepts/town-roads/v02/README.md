# TR-02 — zabudowa, parkingi i dojazdy

2026-12-12. Statyczny projekt mapy, bez aplikacji i firmware.
Użytkownik zaakceptował program zabudowy oraz **robocze powiększenie płyty
z 2400 × 1800 do 2800 × 2100 mm**, aby zachować 13 budynków i 40 stanowisk.
Rozmieszczenie i parametry manewrowe poniżej są propozycją projektową do oceny.

![Plan zabudowy](town-built-plan.png)

- [Plan PNG](town-built-plan.png) / [edytowalny rzut SVG](town-built-plan.svg).
- [Kontrola manewrów PNG](town-built-maneuvers.png) / [SVG](town-built-maneuvers.svg).
- [Geometria](layout-concept.json), [tory tylnej osi](maneuver-paths.json),
  [wyniki kontroli](geometry-check.json).

## Co zachowano, co zmieniono

Bazą jest [TR-01](../v01/README.md). Współrzędne węzłów i punktów kontrolnych
krzywych powiększono 7/6. Zachowano powiązania 15 węzłów / 24 odcinków,
kierunki jazdy, 3 ronda, 5 sygnalizacji, 3 skrzyżowania z pierwszeństwem oraz
4 ulice jednokierunkowe. Szerokości jezdni nadal wynoszą 110/100/70 mm;
samochód i wyposażenie nie są skalowane razem z płytą.
Promienie zewnętrzne rond zwiększono 7/6, utrzymując pierścień jezdni 65 mm.
Wszystkie wcześniejsze mapy pozostają bez zmian.

Dodano 13 obrysów budynków, 6 parkingów, 6 wjazdów i 6 oddzielnych wyjazdów.
Z04 pozostaje wolna. Zieleń Z03/Z05/Z10 to rezerwa; wyposażenie parku,
chodniki, przejścia, drzewa i latarnie będą osobną warstwą.

## Budynki i bilans postoju

Wymiary są w milimetrach makiety. Prostokąty oznaczają maksymalny rzut bryły
wraz z przyszłymi wystającymi elementami dachu; wysokości i CAD nie ustalono.

| Strefa | Budynki | Obrys pojedynczego budynku | Parking | Stanowiska |
| --- | --- | --- | --- | ---: |
| Z09 | M1–M4: 4 domy; M5: budynek 4 mieszkań | 100 × 80; 140 × 95 | P1, numery 01–12 | 12 |
| Z02 | M6–M7: 2 bliźniaki | 150 × 85 | P2, 13–20 | 8 |
| Z07 | C1: urząd i biblioteka; C2: sklep, piekarnia, kawiarnia | 125 × 90; 160 × 85 | P3, 21–28 | 8 |
| Z01 | W1: hala/magazyn; W2: administracja | 180 × 120; 110 × 80 | P4, 29–34 | 6 |
| Z08 | H1: mały szpital z przychodnią | 180 × 115 | P5, 35–38 | 4 |
| Z06 | K1: komisariat | 120 × 85 | P6, 39–40 | 2 |
| **Razem** | **13 budynków** | | **6 parkingów** | **40** |

Stanowiska 35 i 39 są zarezerwowane odpowiednio dla karetki i radiowozu.
Pozostałe 38 służy mieszkańcom i użytkownikom obiektów. Flota nadal liczy
20–30 pojazdów; 40 miejsc nie oznacza 40 aut w scenariuszu.
Przykładowy bilans nocny dla 30 aut: 20 miejsc osiedlowych + 8 publicznych
w centrum + 2 służbowe. Wymaga to dopuszczenia nocnego postoju mieszkańców
w centrum; docelowy skład floty i dojścia piesze pozostają do ustalenia.
Dziesięć pozostałych miejsc daje zapas do zmiany celów podróży.
Domy korzystają ze wspólnych parkingów, bez osobnych garaży i podjazdów.

## Wjazdy, wyjazdy i manewrowanie

| Parking | Wjazd | Wyjazd |
| --- | --- | --- |
| P1 | Parkowa, J11–J5 | Zachodnia, B6–B7 |
| P2 | al. Miejska, J8–J9 | Północna, J1–J2 |
| P3 | Ogrodowa, J12–J11, zgodnie z jednokierunkowością | al. Miejska, J8–J9 |
| P4 | Lipowa, J2–J9 | Północna, J2–B3 |
| P5 | Południowa, B4–J5 | Wschodnia, R2–B4 |
| P6 | Szkolna, J10–R3 | Rynek, J9–J11, zgodnie z jednokierunkowością |

Wewnątrz parkingów obowiązuje jeden kierunek. Stanowisko ma **76 × 44 mm**,
alejka **140 mm**. Dojazdy mają nominalnie 80 mm, przy połączeniu z ulicą
są przycięte do granicy właściwego pasa. Rzeczywiste obwiednie mieszczą się
w sumie powierzchni ulicy, dojazdu i parkingu.
Za ostatnim stanowiskiem pozostawiono 100 mm przedłużenia nawierzchni.
Nie należy dodawać tam następnego miejsca ani ustawiać słupów.

Auto przejeżdża nieco za wybrane miejsce, cofa po łuku R70, następnie cofa
prosto na stanowisko. Wyjeżdża przodem odwrotnym torem i jedzie do wyjazdu.
Nie musi zawracać na końcu ani wycofywać na ulicę.

**Jeden poruszający się samochód na całym parkingu wraz z jego dojazdami.**
Przed wjazdem trzeba zarezerwować wolne miejsce i przejazd; konflikt przy
włączeniu do ulicy również wymaga rozdzielenia w czasie. Wyznaczone pozycje
oczekiwania przed wyjazdem utrzymują cały powiększony obrys poza jezdnią.
Symbole STOP oznaczają regułę/pozycję oczekiwania, nie lokalizację fizycznych
słupków. Rozmieszczenia słupków, sygnalizatorów i przejść jeszcze nie sprawdzano.

Karetka i radiowóz mają własne stanowiska, ale korzystają ze wspólnych dojazdów
odpowiedniego parkingu. Nie zaprojektowano niezależnego pasa awaryjnego.
Podczas manewru innego auta służby mogą krótko czekać; przyszłe sterowanie musi
nadawać im priorytet. To ograniczenie względem pomysłu osobnego podjazdu karetki
z wcześniejszej propozycji, a nie deklaracja bezwarunkowo wolnego wyjazdu.

## Wynik kontroli geometrycznej

Przyjęto auto **60 × 28 × 25 mm**, rozstaw osi 34,5 mm, tylny zwis 17,5 mm,
przód 42,5 mm od tylnej osi, promień jej toru **70 mm**. To około 26,2°
zastępczego kąta skrętu modelu rowerowego; rzeczywisty mechanizm wymaga pomiaru.
Obrys ruchomego auta i każdego zaparkowanego auta powiększono o **3 mm na stronę**.
Kontrola jest płaska, nie obejmuje wysokości ani prześwitu.

Sprawdzono **80 pełnych przebiegów**: dla każdego z 40 stanowisk wjazd z ulicy
z zaparkowaniem oraz wyjazd ze stanowiska do ulicy. Pozostałe 39 miejsc były
zajęte w każdej próbie. To celowo ostrzejsza próba przestrzeni niż docelowa flota.

- Wszystkie 80 przebiegów bez kolizji z pozostałymi autami i budynkami.
- Wszystkie 12 dojazdów mieści powiększony obrys na właściwym pasie ulicy.
- Najmniejszy odstęp między obwiednią manewru a innym, już powiększonym autem:
  **7,717 mm**; oba auta mają już uwzględnione marginesy 3 mm.
- Najmniejszy odstęp obwiedni manewru od budynku: **22,949 mm**.
- Budynki zachowują co najmniej **17 mm** do nawierzchni parkingów/dojazdów
  oraz **20 mm** między własnymi obrysami. Wszystko mieści się na płycie.

Tory dojazdów składają się z łuków R70 i odcinków prostych. Obwiednia powstaje
z otoczek wypukłych kolejnych powiększonych obrysów, dodatkowo rozszerzonych
o 0,03 mm. Parametry próbkowania są zapisane w raporcie; tolerancja numeryczna
granicy nawierzchni wynosi 0,1 mm. Pozy zapisane w JSON opisują środek tylnej
osi w mm i kąt w radianach. Początek mapy: lewy dolny narożnik, x w prawo,
y ku północy. Tor stanowiska jest zapisany dla cofania; wyjazd to odwrócona
kolejność tych samych pozycji z jazdą naprzód. Pełny przebieg łączy tor
wjazdu, prosty odcinek alejki i tor stanowiska, analogicznie dla wyjazdu.

Nie zweryfikowano jednoczesnego ruchu, kolejek, faz świateł ani wszystkich
skrętów przez skrzyżowania i ronda miasta. Nie potwierdzono jeszcze R70,
dokładności prowadzenia 3 mm, poślizgu ani czasu przestawienia kierownicy
fizycznego samochodu. Wynik nie jest certyfikacją gotowej makiety.
Większe wozy dostawcze i autobusy wymagają osobnego sprawdzenia.

## Następny krok

Ocena rozmieszczenia przez użytkownika, potem chodniki i przejścia z zachowaniem
sprawdzonych przestrzeni manewrowych. Przed zamrożeniem wymiarów fizycznych:
próba prototypu auta i kontrola wszystkich torów skrzyżowań/rond.
Pliki JSON są dokumentacją geometrii; komponent wykonywalnej mapy w wydaniu
pozostaje `planned`. Nie utworzono programu ani modeli do druku.
