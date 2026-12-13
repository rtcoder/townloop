# CT-04 — kontrola pełnych torów i korekty mapy

2026-12-13. Użytkownik zaakceptował charakter CT-03 i zlecił sprawdzenie
dojazdów, skrętów oraz rond z poprawieniem ciasnych miejsc. Zachowano płytę
**1200 × 1200 mm**, auto **60 × 28 × 25 mm**, 15 stanowisk, dziewięć budynków
i dwa ronda. To statyczny projekt geometryczny, bez aplikacji i firmware.
[CT-03](../v03/README.md) pozostaje do porównania.

![Poprawiona mapa](compact-town.png)

[Mapa PNG](compact-town.png) · [SVG](compact-town.svg) ·
[geometria nawierzchni](layout-concept.json) · [95 sprawdzonych torów](verified-paths.json) ·
[raport](geometry-check.json) · [kontrola po ponownym odczycie](read-back-check.json).

## Dojazdy i parkowanie

[Arkusz torów parkingowych PNG](parking-check.png) / [SVG](parking-check.svg).

Sprawdzono **15 pełnych wjazdów z ulicy na stanowisko i 15 pełnych wyjazdów
ze stanowiska na ulicę**. Wjazd obejmuje jazdę przodem z właściwego pasa,
przejazd alejką, zatrzymanie i cofanie na miejsce. Wyjazd odbywa się przodem.
To rozszerzenie kontroli CT-03, która obejmowała tylko lokalny manewr w alejce.

- Wszystkie osiem dojazdów zastąpiono torami stycznymi do pasa ulicy i osi
  alejki, z łukami co najmniej R70. Przesunięto część miejsc włączenia.
- Przyjęto **wjazdy i wyjazdy wyłącznie w prawo**, po stronie sąsiadującej
  z parkingiem. Dzięki temu dojazd nie przecina przeciwnego pasa.
- P1 przesunięto o **20 mm wstecz wzdłuż alejki**: około −5,18 mm w X
  i −19,32 mm w Y. Usunięto niewykorzystywany początkowy odcinek alejki 24 mm,
  pozostawiając wszystkie zatoki i 100 mm rezerwy za ostatnim miejscem.
  Początek alejki łączy się bezpośrednio z nowym dojazdem. Pełne tory po tej
  zmianie zostały sprawdzone; nie przyjęto krótszego auta ani mniejszego skrętu.
- Na każdym wyjeździe wyznaczono pozycję STOP, w której cały powiększony obrys
  auta pozostaje poza ulicą. Odległości od ulicy: P1 7,61 mm, P2 12,16 mm,
  P3 10,91 mm, P4 11,36 mm. To geometryczne pozycje postoju, nie obliczone
  drogi hamowania przy konkretnej prędkości.
- Najmniejsza odległość powiększonej obwiedni manewru od innego zaparkowanego
  auta wynosi około **10,91 mm**. Jedno auto manewruje na całym parkingu wraz
  z dojazdami naraz; pozostałe są nieruchome.

Parkingi nadal mają 4 + 4 + 4 + 3 miejsca, w tym 14 dla karetki i 15 dla policji.
Alejki 140 mm, stanowiska 76 × 44 mm. Dojazdy nominalnie 80 mm mają miejscowo
profil dopasowany do obwiedni i sąsiedniego pasa. Wiążąca jest zapisana powierzchnia,
nie narysowanie jednakowego pasa wzdłuż osi. Flota nadal 20: pięć aut poza miejscami.

## Skrzyżowania i łuki ulic

[Arkusz skrętów PNG](junction-check.png) / [SVG](junction-check.svg).

W pierwszej próbie, przy krótkich odcinkach podejścia, nie znaleziono torów R70
dla trzech relacji. Wydłużenie odcinków wejścia/wyjścia manewru i poszerzenia
nawierzchni pozwoliły je poprowadzić. Dodatkowo odrzucono warianty korzystające
z alejki parkingowej. Przesunięcie P1 zwolniło miejsce dla skrętu przy centrum.

| Węzeł / rodzaj | Sprawdzone relacje |
| --- | ---: |
| B — północ, sygnalizacja | 4 |
| J — centrum, sygnalizacja | 7 |
| E — południe, pierwszeństwo ulicy obwodowej | 4 |
| A, C, D, F — połączenia kolejnych łuków ulicy dwukierunkowej | 8 |
| K — połączenie odcinków ulicy jednokierunkowej | 1 |
| **Razem poza rondami** | **24** |

Wszystkie powyższe relacje mieszczą się w poprawionej nawierzchni i nie wchodzą
na moduły parkingowe ani w budynki. Dodano około **15 497 mm² = 155 cm²**
nawierzchni ulicznej (około 1,08% płyty), głównie przy B, J i E. Nie powiększano
płyty. Węzły A/C/D/F/K obejmują ciągłość łuków, a nie dodatkowe sygnalizacje.

Sprawdzono także **23 kierunkowe tory pasów ulic**. Poza obszarami podejścia
do skrzyżowań obwiednie przeciwległych kierunków nie przecinają się;
najmniejsza odległość wynosi około 9,75 mm, już po rozszerzeniu obu aut o 3 mm.
Najmniejszy próbkowany promień toru pasa wynosi około 82,59 mm.
Na skrzyżowaniach tor może przecinać tor innego kierunku — wymaga sterowania.

## Ronda

[Arkusz rond PNG](roundabout-check.png) / [SVG](roundabout-check.svg).

Sprawdzono **18 pełnych relacji**: na każdym rondzie trzy wloty × trzy wyloty,
w tym zawracanie do ulicy, z której auto przyjechało. Każdy tor obejmuje podejście
właściwym pasem, wjazd, jazdę po pierścieniu i wyjazd na właściwy pas.
Promień toru tylnej osi na pierścieniu wynosi 70 mm. Wyspy i średnice zewnętrzne
nie wymagały zmiany: nadal Ø80 i Ø210 mm. Powiększone obrysy nie przecinają wysp.
Poza rondami zawracania nie uwzględniono w dozwolonych manewrach tego projektu.

## Model, zapis i kontrola

- Auto: 60 × 28 mm w rzucie, przednia krawędź 42,5 mm przed tylną osią,
  tylny zwis 17,5 mm. Obrys rozszerzony o 3 mm z każdej strony: 66 × 34 mm.
- Minimalny promień tylnej osi 70 mm; połączenia składają się ze stycznych
  łuków i prostych. Tory pasów bazują na krzywych Béziera i przesunięciu na prawy pas.
- Obwiednia obejmuje prostokąt auta w kolejnych pozycjach oraz wypukłe otoczki
  między sąsiednimi pozycjami, z dodatkowym buforem numerycznym 0,035 mm.
- Ponownie odczytano zapisane pliki i sprawdzono **95 torów**: 30 parkingowych,
  24 połączenia ulic, 18 relacji rond i 23 tory pasów. Kontrola zachowuje otwory
  geometrii, w tym wyspy; nie traktuje wnętrza całej pętli jako nawierzchni.
- W kontroli numerycznej z par pozycji minimalny oszacowany promień wyniósł
  69,952 mm przy tolerancji odczytu 0,2 mm. Łuki konstrukcyjne mają R70 lub więcej;
  tolerancja numeryczna nie jest obniżeniem wymagania mechaniki samochodu.
- Graf rozróżniający kierunki pasów i przyłączenia parkingów jest spójny:
  każdy parking jest osiągalny i ma drogę powrotną.

Jednostki: mm i radiany, początek w lewym górnym rogu płyty, Y w dół.
W `layout-concept.json` pola `*_geojson` zawierają rzeczywiste wielokąty nawierzchni
z otworami; dane nie są współrzędnymi geograficznymi. Starsze osie ulic same
nie odtwarzają lokalnych poszerzeń. `verified-paths.json` opisuje pozycje tylnej osi,
a dla parkowania także początek odcinka cofania. To dane kontroli, nie firmware.
Arkusze PNG/SVG pokazują tory tylnej osi; weryfikacja obejmuje pełną obwiednię.

## Warunki użycia i granice wyniku

**Wynik jest pozytywny dla przyjętego modelu geometrycznego, a nie dla
niezbudowanego jeszcze samochodu.** Przed wykonaniem całej floty trzeba zmierzyć
rzeczywisty R70, luzy, zachowanie opon i dokładność lokalizacji. Sprawdzono powolny
ruch kinematyczny; nie sprawdzono czasu skręcania serwa, poślizgu ani hamowania.

Przejazdy, których obwiednie się przecinają, muszą być rezerwowane i wykonywane
osobno. Dotyczy to również dojazdów nachodzących na obszar manewru skrzyżowania.
Nie wolno zatrzymać auta na krótkich fragmentach S08 (F–R1, około 62 mm między
obszarami podejścia) i S13 (K–E, około 22 mm): są krótsze niż powiększony obrys
auta 66 mm. Rezerwację trzeba objąć sąsiednie obszary łącznie. Nie jest to jeszcze
projekt faz świateł, pojemności kolejek ani dowód płynnego ruchu całej floty.

Budynków nie przesuwano. Przy M2 odległość od nowego dojazdu wynosi około 5 mm;
pozostałe odstępy to co najmniej około 15 mm. Ta wąska przestrzeń nie jest pełnym
chodnikiem. Chodniki, dojścia, dachy i fizyczne słupki wymagają osobnego projektu.
