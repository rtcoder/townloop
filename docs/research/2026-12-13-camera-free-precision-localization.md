# Lokalizacja bez kamer — porównanie dokładności

Data sprawdzenia: 2026-12-13. Analiza źródeł, bez pomiarów sprzętowych.
Użytkownik zlecił porównanie różnych czujników z naciskiem na dokładność.
Nie zatwierdził zakupu, zmiany architektury auta ani powrotu do ML-01.

Punkt odniesienia: płyta 2800 × 2100 mm, 30 aut 60 × 28 × 25 mm,
unikalne ID i automatyczne rozpoznanie po ręcznym przestawieniu. Potrzebne są
XY i kierunek także na postoju. Cel 1–3 mm pozostaje niepotwierdzony.

## Wniosek

Istnieją bezkamerowe systemy o dokładności poniżej milimetra. Nie znaleziono
jednak potwierdzonego, gotowego rozwiązania spełniającego jednocześnie nasze
gabaryty, swobodny ruch, identyfikację 30 aut i 1–3 mm na całej zabudowanej płycie.
To wynik przeglądu, nie twierdzenie o fizycznej niemożliwości.

Najmocniejsza znaleziona specyfikacja pełnego pomiaru pozycji i orientacji to
przewodowy Polhemus VIPER. Bez przewodów warto odróżnić gotowy Lighthouse od
badawczego radaru Hawkeye i własnego układu IR/PSD. Żaden nie ma wykazanego
spełnienia naszego celu. To kandydaci do dalszych prób, nie gotowy BOM.

## Jak czytać liczby

- Dokładność pozycji: zgodność ze współrzędnymi odniesienia po kalibracji.
- Powtarzalność/jitter: rozrzut wskazań. Mały rozrzut może współistnieć ze stałym
  przesunięciem wynoszącym kilka centymetrów.
- Rozdzielczość: najmniejsza rozróżniana zmiana; nie określa błędu bezwzględnego.
- Błąd odległości do odbiornika nie jest błędem XY ani 3D.
- RMS na osi, średnia odległość, mediana, P90 i błąd maksymalny to różne metryki.
  Wynik statyczny nie dowodzi takiego samego wyniku podczas jazdy.

## 1. Profesjonalne śledzenie elektromagnetyczne

**Polhemus VIPER:** aktualna broszura podaje 0,38 mm RMS dla X/Y/Z i 0,10° RMS
orientacji dla FT-Standard z TX2/TX4/HR, w promieniu 76 cm od źródła. Mniejsze
czujniki mogą zmniejszyć obszar tej dokładności. Pomiar obejmuje sześć stopni
swobody, bez widoczności optycznej. Do 16 czujników i cztery źródła na system.
To czujniki połączone przewodami z jednostką systemową, a specyfikacja obowiązuje
w magnetycznie czystym środowisku przy wyłączonym FTT.
[Produkt](https://polhemus.com/all-trackers/viper),
[broszura 2025, aktualnie podlinkowana przez producenta](https://pom-craft.files.svdcdn.com/staging/downloads/Viper-Brochure-2025-Updated-to-use.pdf?dm=1771943781).

Wniosek dla Townloop: bardzo dobry punkt odniesienia dokładności, lecz przewody
do poruszających się aut dyskwalifikują standardowy zestaw. Trzeba też zbadać
wpływ silników, magnesów i metalu; nie przenosić wyniku na całą płytę ani na
miniaturowy czujnik bez potwierdzenia konfiguracji.

**LIBERTY LATUS:** bezprzewodowe znaczniki emitujące pole i zewnętrzne odbiorniki.
Broszura rev. November 2017 podaje 2,54 mm w szczególnym układzie jednego
znacznika i odbiornika oddalonych o 76,2 cm, ale typową dokładność instalacji
25,4–76,2 mm. Znacznik 88,9 × 42,2 × 24,6 mm jest większy od auta; system
obsługuje maksymalnie 12 znaczników. Nie rozwiązuje naszego zadania.
[Broszura producenta](https://files.polhemus.com/production/downloads/LIBERTY_LATUS_brochure_1.pdf).

## 2. Lighthouse: lasery i fotodiody, bez kamer

Stacje wysyłają omiatające płaszczyzny IR; czujniki na pojeździe mierzą chwile
ich przejścia. Bitcraze deklaruje w obszarze 5 × 5 m precyzję względną lepszą
niż 1 mm, ale dokładność bezwzględną lepszą niż 10 cm. Potrzebna jest widoczność
stacji i kalibracja ich położenia. To nie deklaracja błędu pozycji 1 mm.
[Dokumentacja systemu](https://www.bitcraze.io/documentation/system/positioning/ligthouse-positioning-system/).

Badanie z 2021 r. pokazuje jitter LH2 0,3 mm dla crossing-beam i 0,7 mm dla EKF.
Sekcja wyników podaje średnią/medianę błędu pozycji 2–4 cm; wniosek artykułu
podaje około 1 cm, więc dokument jest niespójny w podsumowaniu. Nie wybieramy
korzystniejszej liczby jako gwarancji; oba wyniki przekraczają cel Townloop.
[Publikacja autorów](https://whoenig.github.io/publications/2021_ICRA-Swarm-workshop_Taffanel.pdf).

Deck Bitcraze ma 27 × 39 × 3,5 mm i cztery odbiorniki. Po obróceniu 39 mm
wzdłuż auta mieści się sam obrys PCB, pozostawiając tylko 0,5 mm na stronę
szerokości. Nie potwierdza to montażu, złącza, obudowy, zasilania ani integracji
z naszym sterownikiem. Nie jest samodzielnym kompletnym trackerem.
[Płytka](https://www.bitcraze.io/products/lighthouse-positioning-deck/).

Ocena: sensowny kandydat na kompaktowy prototyp bez kamer, lecz nie potwierdzony
wariant 1–3 mm. Czujniki znajdują się w aucie, co wymaga zmiany wcześniejszego
założenia o pomiarze wyłącznie z planszy. Centralne planowanie ruchu można zachować;
przesyłanie pomiarów/pozycji jest osobnym zadaniem integracyjnym. Obciążenie radia
i brak widoczności za budynkami wymagają próby z flotą, nawet gdy stacje tylko nadają.

## 3. Radar mmWave z identyfikowanymi znacznikami — Hawkeye

Projekt badawczy wykorzystuje 24 GHz Eval-TinyRad i własne znaczniki backscatter.
Wyniki należy czytać osobno: 2,5 mm mediany błędu odległości, 8,7 mm mediany
błędu 2D (P90 15,9 mm, dwa radary, geometria 100 m), 8,9 mm mediany 3D
w pomieszczeniu. Test 100 znaczników dał medianę 3D 19,9 mm i P90 48,4 mm.
Nie przenosimy wyniku pojedynczej odległości na flotę. Sama płytka sterująca
26,67 × 38,354 mm nie obejmuje całego znacznika z antenami i zasilaniem.
[Publikacja, sekcje 5.1–5.6](https://arxiv.org/html/2301.02402v1).

Ocena: interesujący radiowy kierunek badawczy, znacznie bardziej obiecujący pod
względem dokładności niż zwykłe UWB. Brak gotowego zestawu zweryfikowanego dla
naszych aut, montażu dwóch znaczników, wszystkich orientacji i 30 pojazdów.
Skrócenie dystansu i dołożenie kotwic nie gwarantują błędu maksymalnego 3 mm.

## 4. IR i analogowe detektory położenia PSD

PSD mierzy położenie plamki światła, nie rejestruje obrazu. Przykład S5991-01:
obszar 9 × 9 mm, rozdzielczość 1,5 µm przy podanych warunkach prądu/pasma;
błąd detekcji typowo ±150 µm, maksymalnie ±250 µm w określonym centralnym obszarze.
[Karta Hamamatsu S5990/S5991](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/s5990-01_etc_kpsd1010e.pdf).

Przykład własnego przeliczenia: odwzorowanie 1000 mm terenu na 9 mm detektora
daje 0,167 mm ekwiwalentu rozdzielczości, ale ±16,7 mm typowego błędu samego
detektora przed kalibracją, tam gdzie obowiązuje jego specyfikacja. Dochodzą
optyka i geometria. Nie jest to dowód dokładności submilimetrowej całego systemu.

Propozycja: dwa kodowane emitery IR na aucie, nieruchome głowice PSD z optyką
i sterowaniem centralnym. Głowice potrzebują widoczności emiterów i kalibracji;
ich podwyższone rozmieszczenie byłoby nową propozycją, nie wcześniejszą zgodą
na podniesione kotwice radiowe. Dwa emitery pozwalają wyznaczać kierunek.
Trzeba rozdzielić 60 emiterów w czasie lub sygnale: jednoczesne plamki w prostym
odczycie dają wspólny środek, nie osobne pozycje. Możliwy własny projekt, bez
zweryfikowanej dokładności 1–3 mm i bez gotowego BOM.

## 5. Dostępne UWB i ultradźwięki

Qorvo DWM3001C: deklaracja producenta <15 cm w 2D, <30 cm w 3D.
Gabaryt modułu 27 × 19,13 × 3,2 mm, obsługa TWR/TDoA. Skalowalność ID nie
rozwiązuje dokładności. Nie wybierać tego modułu na podstawie założenia, że
16 kotwic automatycznie sprowadzi błąd do 1–3 mm.
[Qorvo](https://www.qorvo.com/products/p/DWM3001C).

Marvelmind: instrukcja podaje ±2 cm pomiaru odległości między beaconami przy
poprawnie przyjętej prędkości dźwięku. To również nie gotowa podstawa dla 3 mm
błędu XY; temperatura, geometria, odbicia i obsługa wielu aut wymagają uwagi.
[Instrukcja producenta](https://marvelmind.com/operating_manual/advanced/).

## 6. Metrologia i napędy planarne — dokładne, ale zmieniają zadanie

Renishaw XL-80: ±0,5 ppm dokładności pomiaru liniowego z odpowiednią kompensacją,
czyli ±0,5 µm na 1 m. To interferometryczny pomiar przemieszczenia w ustawionym
torze optycznym, nie automatyczny lokalizator XY/ID swobodnie jadących 30 aut.
[Producent](https://www.renishaw.com/en/8268.aspx).

Beckhoff XPlanar APS4322: powtarzalność ≤±10 µm, nie deklaracja absolutnej
dokładności mapy. Płyta napędowa 240 × 240 mm, obsługiwane ruchome platformy
115/127/235 mm szerokości. Za duże dla auta; to wymiana napędu i planszy,
nie dołożenie czujnika do istniejącej koncepcji.
[Producent](https://www.beckhoff.com/en-en/products/motion/xplanar-planar-motor-system/apsxxxx-xplanar-tiles/aps4322-0000-0000.html).

## Proponowany następny krok

Nie kupować floty na podstawie najlepszego numeru w tabeli. Jeżeli dopuszczamy
odbiorniki w samochodzie, sprawdzić Lighthouse na jednym aucie. Jeżeli czujniki
mają pozostać nieruchome przy planszy, PSD i Hawkeye pozostają pracami badawczymi.
Profesjonalne EM wymagałoby potwierdzenia przez dostawcę kompaktowej konfiguracji
bez przewodów, a nie samodzielnego założenia, że da się odłączyć kabel VIPER.

Próba odbiorowa: znane pozycje w całym obszarze i różne kąty auta, pomiary przed
i po włączeniu napędu, jazda, parkowanie obok innych aut, zasłonięcia, ponowne
rozpoznanie po przestawieniu oraz pełna flota. Raportować błąd XY, kąt, P95/P99,
obserwowane maksimum, pomyłki ID, braki i wiek pomiaru, nie tylko średnią.
Przykładowo 100 mm/s i 30 ms wieku próbki to już 3 mm przebytej drogi bez
kompensacji. Zapas obrysu 3 mm obejmuje też kąt, mechanikę i regulację jazdy.

Nie wykonano testów fizycznych, zakupów, kontaktu z dostawcami ani zmian mapy.
