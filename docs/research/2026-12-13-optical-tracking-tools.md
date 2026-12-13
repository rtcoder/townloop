# Narzędzia do dokładnego śledzenia aut — przegląd rynku

Sprawdzone 2026-12-13. Zakres: lokalizacja kamerami nad makietą 2800 × 2100 mm,
30 aut 60 × 28 × 25 mm, ID po przestawieniu oraz pozycja i kierunek na postoju.
Użytkownik zlecił wyszukanie narzędzi dających najlepszą dokładność. Nie wybrał
systemu, budżetu ani nie zatwierdził zakupu/implementacji. Źródła pierwotne poniżej.

## Wniosek

Najmocniej udokumentowany kandydat gotowego systemu z tego przeglądu: **OptiTrack
PrimeX 41 + Motive**, z osobno rozwiązanym ID małych podobnych obiektów.
Alternatywa profesjonalna do porównania w demonstracji: **Vicon Vero + Tracker**.
Do własnej konstrukcji: **kamery przemysłowe mono global shutter + dobra optyka
+ AprilTag 3 + OpenCV/ChArUco**. Dla tej konfiguracji nie ma katalogowej gwarancji
błędu całej makiety; jej zaletą jest kontrola nad ID i brak elektroniki lokalizacji
w samochodach. Nie ustalono zwycięzcy na podstawie wspólnego testu sprzętowego.

## Gotowe systemy

### OptiTrack PrimeX 41 + Motive

Producent podaje dla PrimeX 41: 2048 × 2048, 180 Hz przy pełnej rozdzielczości,
latencję 5,5 ms i dokładność 3D ±0,1 mm [1]. Wariant **41W** ma deklarowane
±0,3 mm — nie utożsamiać modeli. Strona produktu opisuje dokładność jako typową
dla obszaru 9 × 9 m; 14 mm marker w przypisie odnosi się do szacowania zasięgu,
nie traktujemy tego jako pełnego protokołu badania dokładności [2].
5,5 ms nie jest opóźnieniem całej pętli sterowania Townloop. Potrzebne wiele
kamer, kalibracja, PC, sieć/zasilanie, znaczniki, właściwa licencja Motive i
interfejs wyników do naszego kontrolera. Liczba kamer do wyznaczenia z geometrii.
W otwartych stronach zakupowych nie znaleziono aktualnej ceny kompletnego systemu;
producent kieruje do wyceny. Nie zastępować jej dawnymi cenami z ofert resellerów.

**Problem ID:** Motive definiuje sztywny obiekt przez co najmniej trzy znaczniki,
a producent zaleca cztery lub więcej, jeśli jest miejsce. Pasywne zestawy
powinny mieć rozróżnialną geometrię. Identyczne układy mogą zamienić etykiety po
przesłonięciu lub zbliżeniu obiektów [3]. Dla 30 małych aut to istotna trudność.
Dwa jednakowe odblaski F/R nie rozwiązują ani pełnej konfiguracji Motive, ani ID.

Opcja producenta: aktywne markery LED z rozróżnialnymi ID, stacją synchronizującą
i zgodnym sprzętem/software. Nie zastępuje się ich dowolnymi diodami IR.
Dokumentacja Active Classic opisuje wiązki czterech LED (do ośmiu na tag),
emitery 5 mm i dodatkowe zasilanie; gabarytu całego sterownika w naszym aucie
nie potwierdzono [4]. Konieczna weryfikacja obecnej oferty ActiveIO/Active Classic,
obsługi 30 obiektów i identyfikacji po podniesieniu/przestawieniu. Nie kupować
kamer w założeniu, że te warunki same się rozwiążą.

### Vicon Vero + Tracker

Vero v4.2: 4,2 MP, 180 fps; Vero v2.2: 2,2 MP do 330 fps. Producent opisuje
rodzinę jako zdolną do danych submilimetrowych [5]. Nie znaleziono gwarancji
1–3 mm dla naszego układu, wysokości i znaczników. Cena kompletna do wyceny.

Vicon publikuje także bardziej szczegółowy test: RMSE długości wzorca około
0,201 mm dla Vantage V16 oraz 0,324 mm dla Vantage V5, przy 24 kamerach [6].
**To inne modele i pomiar względnej długości, nie dowód absolutnego błędu XY
naszego auta ani parametr Vero.** Nie porównujemy tej liczby wprost z ±0,1 mm
OptiTrack lub liczbą pikseli kamery. Warto poprosić o demonstrację na naszych
obiektach i kryteriach; nie kontaktowano się z producentami w imieniu użytkownika.

Przejrzano też rodzinę Qualisys Arqus/QTM i dokumentację doboru markerów [7].
Bez wspólnego protokołu i wyceny brak podstaw, by przypisać jej przewagę nad
powyższymi systemami. To alternatywa ofertowa, nie wybrany element Townloop.

## Konkretna konfiguracja do własnego rozwiązania

| Warstwa | Kandydat | Dane producenta / rola |
| --- | --- | --- |
| Kamera | **Basler ace 2 a2A4096-30umPRO** | Mono, Sony IMX545, global shutter, 4096 × 3000, 30 fps, USB 3.0, hardware trigger, C-mount [8] |
| Obiektyw | **Kowa LM12FC24M** | C-mount, 12 mm, format 1,1 cala, klasa 24 MP, ręczna ostrość/przysłona, deklarowana TV distortion 0,26% [9] |
| Identyfikacja i narożniki | **AprilTag 3** | Biblioteka autorów, odczyt kodu i pozy; do porównania z ArUco na tych samych obrazach [10] |
| Kalibracja | **OpenCV + ChArUco** | Kalibracja parametrów kamery/dystorsji, precyzyjne narożniki szachownicy [11] |
| Akwizycja | **Basler pylon** | Dostęp do kamer; konfiguracja wyzwalania i czasu ekspozycji; nie gotowy sterownik miasta [8] |
| Infrastruktura | PC, niezależne tory USB, trigger, światło, stelaż | Do dobrania po pomiarze obciążenia i geometrii; nie założono wydajności posiadanego Pi |

To spójni kandydaci pod względem mocowania i pola obrazowego, nie zatwierdzony
BOM. Kowa obejmuje sensor Baslera 11,22 × 8,22 mm. Obiektyw 12 mm dla pionowego
kadru o wysokości około 1200 mm wymaga z przybliżenia otworkowego około
`1200 × 12 / 8,22 ≈1752 mm` od płaszczyzny znacznika do środka projekcji.
Rzeczywista odległość robocza, margines kadru, ostrość na całym polu i montaż
wymagają kontroli. Jeżeli nie ma około 1,8 m wysokości, trzeba dobrać inną optykę
lub mniejsze pola; nie kupować tego obiektywu bez sprawdzenia miejsca.

Niski procent dystorsji nie jest błędem lokalizacji w milimetrach ani dowodem,
że kalibracja usunie wszystko. Nie wybierać obiektywu wyłącznie po napisie 24 MP.
Potrzebne ostre narożniki na brzegach, stabilny fokus i właściwa przysłona.

### Rozdzielczość i obciążenie — nasze obliczenia

Cztery pola nominalnie 1600 × 1200 mm, z zakładkami, przy sensorze 4096 × 3000:

- wysokość pola / piksele = 1200 / 3000 = **0,40 mm/piksel**;
- szerokość obrazu przy tej skali ≈1638 mm;
- bok kodu 20 mm = **50 pikseli**, bez doliczania białego marginesu;
- dla jednej takiej kamery obejmującej całą płytę: **0,70 mm/piksel**, kod ≈29 px;
- cztery strumienie Mono8, pełna rozdzielczość i 30 fps: około **1,475 GB/s**
  danych obrazu bez narzutu. Jeden wspólny koncentrator USB 5 Gbit/s nie wystarczy.

To parametry próbkowania, **nie deklaracja błędu 0,4 mm**. Subpikselowy pomiar
narożników może pomóc; jakość wydruku, wysokość dachu, dystorsja, światło i czas
od próbki do polecenia nadal mogą dominować. Więcej megapikseli nie zastępuje
kalibracji. Znacznik 20 mm musi zachować biały margines i mieścić się na płaskim
fragmencie dachu. Jedna płaska etykieta daje ID i kierunek, ale krótka baza
ogranicza dokładność kąta; oceniać błąd całego obrysu, nie tylko środka kodu.

### Koszt sprawdzony 2026-12-13

Cena katalogowa netto na stronie Baslera: **1319 EUR/kamera** [8].
Cena netto w europejskim sklepie Kowa: **813 EUR/obiektyw** [9].
Jedna para: **2132 EUR netto**. Cztery pary: **8528 EUR netto**.
To suma samych kamer i obiektywów, bez VAT, dostawy, PC, światła, przewodów,
wyzwalania, stelaża i pracy integracyjnej. Ceny są odczytem stron, nie ofertą
sprzedawcy ani potwierdzeniem dostępności. To konfiguracja nastawiona na jakość,
nie najtańsza droga do pierwszego eksperymentu.

## Oprogramowanie i kalibracja

AprilTag 3 i ArUco porównać na tym samym nagraniu i znanym wzorcu — nie ma
podstaw do ogłoszenia jednego zawsze najdokładniejszym. Nie zmniejszać obrazu
w ciemno przed detekcją; ROI/decymacja wpływają na widoczność małych kodów.
OpenCV zaleca narożniki ChArUco do kalibracji jako dokładniejsze od samych
narożników markerów ArUco [11]. To uzasadnia wybór wzorca kalibracyjnego,
a nie gwarantuje wynikowego błędu całej planszy.

Wzorzec musi być płaski, wymiarowo sprawdzony i widoczny w wielu położeniach.
Najpierw parametry każdej kamery, następnie wspólny układ makiety, wysokości
znaczników i transformacja do podwozia. Pozostawić stałe punkty kontrolne;
walidować niezależne pozycje, nie tylko błąd reprojekcji zestawu kalibracyjnego.
Użyć wspólnego wyzwalania/znaczników czasu i dopasowania wszystkich obserwacji
do jednego sztywnego modelu auta. Filtracja nie może ukrywać błędu przez opóźnienie.

Nie wybrano stosu aplikacji ani wersji bibliotek do implementacji. Nie instalowano
oprogramowania i nie kontaktowano się z producentami.

## Wybór do dalszej oceny

- Jeśli priorytetem jest najwyższa udokumentowana klasa pomiaru i gotowa
  integracja pomiarowa: demonstracja/wycena OptiTrack oraz Vicon z naszym autem.
  Szczególnie udowodnić ID 30 podobnych aut po utracie widoczności i gabaryt markerów.
- Jeśli chcemy rozwijać własny, odtwarzalny system z pasywnymi kodami na dachach:
  jedna kamera przemysłowa z dobraną optyką + AprilTag/OpenCV. Dopiero po próbie
  zwiększać liczbę kamer. Cztery powyższe pary są ilustracją, nie zleceniem zakupów.
- Pierwsze kryteria: pozycja XY, kąt i obrys, P95/P99/maksimum, utraty ID,
  odzyskanie po ręcznym przestawieniu, sąsiadujące auta, zasłanianie budynkiem,
  brzegi/pokrycie kamer, wszystkie 30 aut oraz latencja do polecenia napędu.
  1–3 mm pozostaje celem do wykazania na makiecie, nie obietnicą z katalogu.

## Źródła

1. [OptiTrack PrimeX 41 — specyfikacja](https://www.optitrack.com/cameras/primex-41/specs).
2. [PrimeX 41 — warunki przypisu do parametrów](https://www.optitrack.com/cameras/primex-41).
3. [OptiTrack — Rigid Body Tracking](https://docs.optitrack.com/motive/rigid-body-tracking).
4. [OptiTrack — Active Marker Tracking](https://docs.optitrack.com/active-classic/active-marker-tracking).
5. [Vicon Vero — modele](https://www.vicon.com/hardware/cameras/vero-family/) i [Tracker](https://www.vicon.com/software/tracker/).
6. [Vicon — metodologia i wyniki dokładności](https://www.vicon.com/support/faqs/how-accurate-precise-are-your-systems/).
7. [Qualisys Arqus](https://www.qualisys.com/cameras/arqus/) i [dobór znaczników](https://docs.qualisys.com/qtm/content/running_the_system/ir_markers.htm).
8. [Basler a2A4096-30umPRO — specyfikacja i cena netto](https://www.baslerweb.com/en/shop/a2a4096-30umpro/).
9. [Kowa LM12FC24M — specyfikacja i cena netto](https://www.kowa-lenses.com/LM12FC24M-1.1-12mm-24MP-C-Mount-Lens/12114).
10. [AprilRobotics — AprilTag](https://github.com/AprilRobotics/apriltag).
11. [OpenCV — Calibration with ArUco and ChArUco](https://docs.opencv.org/4.13.0/da/d13/tutorial_aruco_calibration.html).
