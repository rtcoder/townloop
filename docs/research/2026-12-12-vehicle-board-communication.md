# Auto–plansza: centralne sterowanie i lokalizacja w nawierzchni

2026-12-12. Wymagania i porównanie koncepcji, **nie zatwierdzony projekt
wykonawczy**. Bez programowania, zmian mapy, schematów PCB i zakupów.

## Ustalenia użytkownika

- Auto wykonuje polecenia. Plansza ustala jego pozycję i zarządza ruchem.
- Każde auto ma unikalne ID; flota obejmuje 20–30 pojazdów.
- Czujniki mają być w planszy; kamery nad makietą i znaczniki na dachach odrzucono.
- Po ręcznym przestawieniu auta plansza ma sama odczytać jego tożsamość w nowym
  miejscu. Stanowisko rejestracji jako wymagany sposób odzyskiwania ID odrzucono.

Wymaganie to rozdziela **adres radiowy, fizyczną tożsamość i położenie**.
Odebranie odpowiedzi radiowej od auta 17 nie dowodzi, gdzie stoi auto 17.
Czujnik obecności również nie identyfikuje pojazdu.

## Podział odpowiedzialności — propozycja

```text
czujniki w planszy → lokalne moduły pomiarowe → kontroler miasta
                                               ↕
                                       bramki radiowe BLE
                                               ↕
                                      wykonawcze sterowniki aut
```

Kontroler (kandydat: posiadane Raspberry Pi, model do ustalenia) utrzymuje mapę,
ID, zmierzone pozycje i orientacje, ich wiek oraz niepewność. Wybiera trasy,
rezerwuje skrzyżowania i stanowiska oraz wyznacza krótkie nastawy napędu i skrętu.
Działa lokalnie, niezależnie od przeglądarki i Internetu.

Auto nie zna mapy, nie rozpoznaje świateł i nie wybiera trasy. Jego firmware
obsługuje radio, nastawy mostka/serwa, identyfikacyjny nadajnik, limity i zatrzymanie
po utracie poprawnych komend. Może zwracać ACK, napięcie baterii i błędy; to nie
jest samodzielna nawigacja. Dwukierunkowa łączność jest propozycją techniczną,
zgodną z rozdzieleniem decyzji od wykonania, a nie literalnym zakazem nadawania.

Lokalne regulatory prędkości/serwa są dopuszczalną warstwą wykonawczą. Bez
enkodera zadane PWM nie jest pomiarem prędkości, a zadane serwu PWM nie dowodzi
rzeczywistego kąta kół. Do czasu ich pomiaru to plansza zamyka pętlę położenia.

## Lokalizacja i fizyczne ID — porównanie

| Wariant | Odczyt ID po przestawieniu | Ograniczenia | Ocena |
| --- | --- | --- | --- |
| Magnesy i matryca Halli | Same zwykłe magnesy nie przekazują cyfrowego ID | Nakładanie pól sąsiednich aut, silniki, kalibracja, niejednoznaczność | Odrzucony jako jedyne rozwiązanie; rejestracja i podtrzymywanie śladu nie spełniają wymagania |
| Kodowane nadajniki IR pod autem i matryca fotodetektorów w planszy | Odbiorniki odczytują kod auta w miejscu pomiaru | Warstwa drogi musi przepuszczać IR, potrzebne gęste pokrycie i kalibracja | Rekomendowany **kandydat do próby wykonalności**, nie wybór wykonawczy |
| Aktywny znacznik magnetyczny/indukcyjny z kodem i cewki/czujniki w planszy | Możliwe powiązanie odebranego kodu lub odpowiedzi na zapytanie z pozycją | Cewki, sterownik, zakłócenia napędu i sąsiednich aut; brak potwierdzonego miejsca w aucie | Alternatywa, gdy zwykła nieprzezroczysta nawierzchnia jest konieczna |
| RFID/NFC tylko na skrzyżowaniach/parkingach | Tylko przy objętym odczytem punkcie | Brak ciągłej pozycji i orientacji między czytnikami | Może być uzupełnieniem, nie spełnia samodzielnie wymagań |

Pierwotny pomysł próby pasywnych magnesów przestał wystarczać po doprecyzowaniu
wymagania automatycznej identyfikacji w dowolnym miejscu. Nie wykorzystujemy
„ostatniej znanej kolejności” jako dowodu tożsamości po utracie śladu.

Dokumentacja TI opisuje liniowe pomiary położenia magnesu matrycą Halli, ale nie
potwierdza naszego przypadku 30 aut, swobodnego ruchu 2D i identyfikacji [1].
TMAG5273 mierzy trzy składowe pola przez I²C; nie jest czytnikiem ID ani gotowym
lokalizatorem samochodu. Przy wielu sztukach potrzebne są lokalne segmenty
magistrali i zarządzanie adresami po starcie [2].

### Kandydat IR — jak miałby działać

Dwa małe emitery skierowane w dół oznaczają przód i tył samochodu. Każdy wysyła
kod powiązany z `vehicle_id` i oznaczeniem F/R. Sterownik miasta przydziela
okna transmisji, aby sąsiednie auta nie nadawały jednocześnie do tych samych
odbiorników. ID trzeba odczytać, a nie wywnioskować wyłącznie z oczekiwanego okna.
Parowanie części F/R odbywa się po ID i znacznikach czasu. Pomiary sekwencyjne
wymagają uwzględnienia ruchu między próbkami; nie wolno traktować ich jako
jednoczesnych przy dowolnej prędkości.

Pod nawierzchnią znajdują się moduły fotodetektorów z analogowym torem pomiarowym.
Odczyt amplitud kilku detektorów i kalibracja mają umożliwić estymację pozycji
każdego emitera, a dwa emitery — orientacji i położenia tylnej osi przez znany
transform. Sam odbiornik „jest/nie ma sygnału”, np. typowy demodulator pilota,
nie daje automatycznie dokładności milimetrowej. Istnienie elementów do komunikacji
optycznej [3] nie dowodzi wykonalności tej interpolacji na naszej nawierzchni.

Zwykła sklejka, farba asfaltowa czy dowolny czarny plastik nie mogą być uznane
za przepuszczające IR. Do sprawdzenia: materiał warstwy jezdnej, jej grubość,
farba i oznakowanie, rozpraszanie, wysokość emiterów i odbiorników, zabrudzenie,
światło otoczenia, martwe pola i przekazywanie auta między modułami.
Przejścia, linie parkingowe i mocowania nie mogą zasłaniać odczytu.
Dodatkowe emitery i przewody nie mają jeszcze potwierdzonego miejsca w obrysie
60 × 28 × 25 mm ani zaktualizowanego bilansu zasilania.

Nie zakładamy, że kilka czujników pod skrzyżowaniami wystarczy. Dla ilustracji
kosztu pokrycia: kwadratowa siatka co 20 mm to około 2500 punktów/m², co 25 mm
około 1600 punktów/m². Całe 2,8 × 2,1 m to odpowiednio około 14 700 lub 9408
punktów, bez korekty krawędzi. To arytmetyka, **nie wybrany rozstaw ani dowód
wymaganej dokładności**. Każdy punkt oznacza kanał detekcji, nie osobny komputer.
Pokrycie tylko dróg i parkingów zmniejsza skalę, ale wtedy rozpoznanie nie działa
na nieopomiarowanej części płyty. Wymaganie „dowolne miejsce” musi być zachowane
w deklarowanej powierzchni odkładania aut; nie wolno po cichu zawęzić go do bramek.

Przy zakryciu nadajników, braku zasilania auta lub poza zakresem czujników aktywne
IR nie odczyta ID. Kontroler zgłasza brak wiarygodnego pomiaru i wstrzymuje ruch
w obszarze możliwej przeszkody. Automatyczna identyfikacja **wyłączonego** auta
byłaby dodatkowym wymaganiem dla pasywnego znacznika; obecny kandydat jej nie
zapewnia. Po przywróceniu widoczności i zasilania odczyt jest automatyczny, bez
przenoszenia auta do stanowiska rejestracji.

## Łączność radiowa — propozycja niezależna od rodzaju czujników

Kandydat: BLE, układ gwiazdy, Raspberry Pi po USB do dwóch bramek centralnych,
roboczo po 15 aut na bramkę. Podział według ID, a nie strefy geograficznej:
auto nie zmienia bramki przy przejeździe między osiedlami.

W aucie można zachować wcześniej rozważany ANNA-B112 (nRF52832, 6,5 × 6,5 ×
1,2 mm, open CPU) [4]. Bramki na nRF52840 są kandydatem do własnego firmware.
Nordic deklaruje do 20 równoczesnych połączeń w S140 [5], dlatego jedna taka
bramka nie obsłuży 30 stałych połączeń. Dwie po 15 to propozycja podziału, nie
potwierdzony wynik opóźnień i przepustowości. Dobór stosu/SDK pozostaje otwarty;
limit S140 nie jest uniwersalnym limitem każdego stosu BLE.

Nie przyjmujemy też, że sam Bluetooth nieustalonego modelu Raspberry Pi zapewni
odpowiednie sterowanie 30 autami. Nano BLE może posłużyć do prób po ustaleniu
wariantu, Uno do prostych testów urządzeń planszy. Żadna z tych płytek nie jest
zatwierdzonym kompletem elektroniki auta 60 mm.

Alternatywa: własny protokół 2,4 GHz z odpytywaniem i przydziałem czasu; daje
większą kontrolę nad harmonogramem, lecz wymaga więcej pracy protokołowej.
ESP-NOW nie rozwiązuje automatycznie skali: wskazana dokumentacja ESP32 podaje
20 peerów i do 17 szyfrowanych. Większa flota wymaga innej organizacji, np.
wielu bramek lub własnego adresowania broadcast, nie prostego założenia 30 peerów [6].

## ID, polecenia i stany — propozycja kontraktu

- Trwały `vehicle_id` (propozycja: 128 bitów) w pamięci auta i rejestrze projektu.
  Czytelna etykieta `CAR-017` jest aliasem. MAC BLE nie jest trwałym ID projektu.
- Krótki kod optyczny/magnetyczny przypisany jednoznacznie do tego ID. Nie jest
  nadawany ponownie innemu aktywnemu autu w tej samej sesji; duplikat blokuje ruch.
- Osobne `controller_session` i `vehicle_boot_id` odróżniają restarty od kontynuacji.
  Wymiana elektroniki wymaga kontrolowanej aktualizacji powiązania.
- Komenda: wersja protokołu, ID, sesja, numer sekwencji, nastawa napędu ze znakiem
  i jednostką, nastawa skrętu, światła, termin ważności. To krótkie nastawy,
  nie rozkaz „jedź do szpitala” wykonywany samodzielnie przez samochód.
- Przy pierwszym prototypie nastawa silnika może być ograniczonym PWM; `mm/s`
  staje się faktycznie regulowaną wielkością dopiero po zamknięciu pętli prędkości.
- ACK oznacza przyjęcie/odrzucenie komendy. Telemetria podaje ostatnią zastosowaną
  sekwencję, błędy i baterię. Dotarcie do miejsca potwierdzają pomiary planszy.
- Duplikaty są idempotentne i nie przedłużają ważności; stare sesje i starsze
  sekwencje są odrzucane. Kolejka nie może odtwarzać zaległych nastaw ruchu.
- Termin ważności wymaga uzgodnionego czasu monotonicznego i ograniczonego błędu
  synchronizacji albo równoważnego mechanizmu świeżości. Sam TTL liczony od
  odebrania opóźnionego pakietu nie dowodzi świeżości polecenia.
- Zanik ważnych komend uruchamia lokalny watchdog i ustalony tryb zatrzymania.
  Samo wyłączenie PWM nie gwarantuje hamowania; drogę zatrzymania trzeba zmierzyć.
- Start/restart/niejednoznaczne ID: auto rozbrojone. Utrata pozycji: zatrzymanie
  auta i blokada możliwego obszaru konfliktu. Po ponownym odczycie ID/pozycji
  potrzebne jest nowe zezwolenie centrali; dawna komenda nie wznawia ruchu.

Moduły planszy proponujemy łączyć przewodowo lokalną magistralą RS-485 z kontrolerem,
z odpytywaniem, CRC i znacznikami czasu. I²C/SPI pozostają krótkimi połączeniami
na modułach. Topologia, terminacja, zasilanie i szybkość magistrali do policzenia
po ustaleniu liczby kanałów. Dane pomiarowe obejmują `id`, `x_mm`, `y_mm`,
`heading_rad`, czas, niepewność, status i źródłowy moduł; pozycja zadana jest osobna.

## Co trzeba udowodnić przed wyborem wykonawczym

Najpierw próbka nawierzchni z matrycą i dwoma nadajnikami, potem jeden prawdziwy
samochód, następnie 2–3 auta obok siebie. Nie kupować wyposażenia całej płyty.

Sprawdzić: odczyt ID bez ruchu i po przełożeniu auta, położenie i orientację
w każdej pozycji próbki, granice modułów, cofanie, sąsiednie zajęte miejsca,
zakłócenia napędu, oświetlenie, utratę sygnału, restart i opóźnione polecenia.
Na końcu test 30 urządzeń radiowych i pełnego harmonogramu pomiarów; emitery F/R
wszystkich aut zajmują czas, więc wynik dla jednego auta nie skaluje się sam.

Margines 3 mm w TR-02 nie został potwierdzony sprzętowo i nie jest wyłącznie
budżetem czujnika. Zawiera błąd położenia, orientacji, opóźnienia i prowadzenia.
Przykładowy konserwatywny składnik błędu obrysu:
`e_xy + 45,5 mm × sin(e_kąta) + |v| × wiek_pomiaru + e_sterowania`.
Przy 50 mm/s i pomiarze sprzed 100 ms samo przemieszczenie wynosi 5 mm.
Próg błędu, odświeżanie i prędkość należy dobrać razem; nie deklarujemy dziś
ani dokładności 1 mm, ani pracy całej floty z częstotliwością 50 Hz.
Odstęp zatrzymania musi też uwzględniać timeout, opóźnienie i rzeczywiste hamowanie.

**Następna decyzja:** zaakceptować kierunek próby IR i wymaganie nawierzchni
przepuszczającej IR albo wybrać badanie aktywnego znacznika magnetycznego.
Żaden z tych wariantów nie jest jeszcze potwierdzonym rozwiązaniem dla TR-02.

## Dodatkowy wariant użytkownika: osiem punktów pomiaru odległości

Użytkownik zaproponował punkty w czterech narożnikach i środkach czterech boków
planszy. To propozycja do porównania, nie decyzja o zakupie ani zmianie mapy.
Pomiar odległości to trilateracja, przy nadmiarowych punktach multilateracja;
triangulacja opiera się na kątach. Dla znanej wysokości znacznika rozwiązujemy
pozycję 2D z odległości przestrzennych do znanych współrzędnych kotwic.

Trzy poprawne odległości od niekoliniowych punktów wystarczają w idealnym 2D;
osiem zapewnia nadmiarowość, lepszą geometrię i możliwość odrzucania pomiarów
odstających. Pomiary rzeczywiste nie przecinają się dokładnie: potrzebne jest
ważone dopasowanie i ocena niepewności, z uwzględnieniem czasu pobrania próbki.
Więcej czujników nie usuwa automatycznie błędów anten, odbić, przesłonięć ani
błędnych współrzędnych kotwic. Czujniki na obwodzie mogą być zasłaniane przez
zabudowę lub inne auta, zależnie od wybranej technologii.

Przykład analityczny, nie test Townloop: osiem kierunków o idealnej geometrii
izotropowej, niezależnych i nieobciążonych pomiarach o odchyleniu standardowym
sigma daje w liniowym przybliżeniu sigma/2 na każdą współrzędną. Dla sigma
odległości 10 mm otrzymujemy około 5 mm na współrzędną i 7,1 mm RMS pozycji 2D,
nie 10/8 = 1,25 mm. Nie jest to gwarantowany błąd maksymalny. Rzeczywista
prostokątna plansza, zwłaszcza przy krawędziach, ma inną geometrię błędu.

Najbliższy gotowy wariant radiowy to UWB z adresowanym znacznikiem w każdym
aucie. Kotwice muszą odczytywać sygnał konkretnego ID, a nie odległość do
najbliższej przeszkody. Qorvo DWM3001C obsługuje TWR i TDoA; producent podaje
lokalizację <15 cm w 2D i <30 cm w 3D [7]. To nie potwierdza 3 mm na naszej
planszy, ale też nie stanowi dowodu, że każdy specjalizowany układ UWB ma taki
sam nieprzekraczalny limit. Bluetooth Channel Sounding również nie daje tu
obietnicy milimetrów: Bluetooth SIG opisuje pierwsze implementacje około ±20 cm [8].

W TWR mierzy się czas wymiany wiadomości między znacznikiem a kotwicą. TDoA
wykorzystuje różnice czasów odbioru, wymaga odpowiedniej synchronizacji kotwic
oraz może lepiej skalować liczbę znaczników [9]. Żaden z wariantów nie wymaga nawigacji
w aucie: wyniki i decyzje mogą trafiać do centrali. Przykładowe pełne TWR dla
30 aut × 8 kotwic × 20 aktualizacji/s to 4800 pomiarów odległości/s, z wieloma
ramkami na pomiar; to obciążenie do weryfikacji, nie zadeklarowana wydajność.
Nie wszystkie auta muszą być mierzone z taką samą częstotliwością.

Jeden znacznik pozycji nie określa orientacji samochodu stojącego w miejscu.
Potrzebny jest dodatkowy pomiar orientacji lub dwa rozdzielone punkty na aucie.
Krótka baza na samochodzie 60 mm zwiększa wpływ błędów obu pozycji na kąt.
Wektor ruchu nie zastępuje kierunku ustawienia auta, szczególnie przy cofaniu.
DWM3001C ma 27 × 19,13 × 3,2 mm [7]: nie traktować go jako gotowego zamiennika
ANNA-B112 w dotychczasowym budżecie PCB z całym osprzętem. Potrzebny byłby nowy
bilans miejsca, anteny i zasilania; nie wybrano modułu do samochodu.

Wniosek: układ ośmiu kotwic jest sensowną architekturą pomiarową. Nie ma jeszcze
podstaw, by zatwierdzić ją jako jedyne źródło prowadzenia i parkowania w TR-02.
Następny możliwy krok to próba jednego znacznika w znanych punktach, na postoju
oraz w ruchu, z przesłonięciami; pomiar błędu, skoków i wieku danych. Dopiero
wynik uzasadnia rozwijanie floty lub dołożenie pomiaru dokładnego. Żadna z metod
IR/magnetycznej/UWB nie została przez tę analizę zatwierdzona wykonawczo.

## Źródła producentów, sprawdzone 2026-12-12

1. [TI, Linear Hall-Effect Sensor Array Design, Rev. B](https://www.ti.com/lit/an/slya051b/slya051b.pdf).
2. [TI, TMAG5273 — dokumentacja i karta Rev. C](https://www.ti.com/product/TMAG5273).
3. [Vishay, elementy komunikacji optycznej](https://www.vishay.com/en/optical-sensors/optical-communication/).
4. [u-blox, ANNA-B112 Product Summary, UBX-18006008 R16](https://content.u-blox.com/sites/default/files/ANNA-B112_ProductSummary_UBX-18006008.pdf).
5. [Nordic, S140 SoftDevice Specification](https://docs.nordicsemi.com/r/bundle/sds_s140/page/sds/s1xx/s140.html).
6. [Espressif, ESP-NOW — ESP32, ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_now.html).
7. [Qorvo, DWM3001C — parametry i tryby pomiarowe](https://www.qorvo.com/products/p/DWM3001C).
8. [Bluetooth SIG, Channel Sounding — oczekiwana dokładność](https://www.bluetooth.com/learn-about-bluetooth/feature-enhancements/channel-sounding/).
9. [Qorvo, Getting Back to Basics with UWB](https://www.qorvo.com/-/media/files/qorvopublic/white-papers/qorvo-getting-back-to-basics-with-ultra-wideband-uwb-white-paper.pdf).

Źródła potwierdzają opisane własności elementów/protokołów. Architekturę,
wnioski o skali i warunki prób opracowano dla Townloop; nie są wynikami testów sprzętu.
