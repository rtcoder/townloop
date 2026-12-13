# CT-01 — mała dzielnica, 1000 × 1000 mm

2026-12-13. **Osobny wariant do oceny.** Starsze mapy, w tym TR-02
2800 × 2100 mm, pozostają bez zmian. Tylko projekt mapy, bez aplikacji i firmware.

Użytkownik wybrał: **miasteczko i alternatywne trasy, roboczo 20 aut, miejsca
dla wszystkich, mniej parkingów**. Samochody nadal mają 60 × 28 × 25 mm.
Rozmieszczenie, osiem budynków, organizacja ruchu i podział 18 + 2 są propozycją
asystenta, nie zatwierdzonym projektem wykonawczym.

![Mapa CT-01](compact-town.png)

[PNG](compact-town.png) · [edytowalny SVG](compact-town.svg) ·
[geometria w mm](layout-concept.json) · [zakres kontroli](geometry-check.json).
Początek współrzędnych: lewy górny róg płyty, X w prawo, Y w dół.
SVG zawiera margines i legendę; sam kwadrat płyty ma 1000 × 1000 jednostek mm.
Przy wydruku należy skalować kwadrat płyty, nie całe pole ilustracji.

## Układ i kompromisy

- Jednokierunkowa pętla zgodnie z ruchem wskazówek zegara.
- Poprzeczna ulica ze wschodu na zachód oraz lekko wygięty skrót z północy
  na południe. Łączy je rondo z ruchem przeciwnym do wskazówek zegara.
- Jedno skrzyżowanie z sygnalizacją: południowe połączenie skrótu z pętlą,
  dwa sterowane wloty. Pierwszeństwo pętli i ronda, ustąpienie przy włączeniach
  oraz STOP na wyjazdach z parkingów.
- Cztery domy D1–D4 oraz małe obiekty: praca W, sklep S, szpital H, policja K.
  Wspólne parkingi, bez osobnego podjazdu do każdego domu.
- Dwa parkingi po 10 miejsc z osobnymi wjazdami od północy i wyjazdami na południe.
  Ruch przelotowy korzysta z ulic; parkingi nie służą za objazd korków.

Z północnego skrzyżowania można dotrzeć do południowego przez rondo i środek
albo po wschodniej części pętli. Inne przejazdy wykorzystują ulicę poprzeczną.
Wybór krótszej lub szybszej trasy zależy od kolejki i fazy świateł.
Nie obliczano jeszcze czasów ruchu ani przepustowości.

Ograniczono liczbę budynków, rond, skrzyżowań i nieregularność układu względem
TR-02. Wszystkie ulice są jednokierunkowe, aby zostawić miejsce na zabudowę
i manewry. Budynki są umownymi, małymi bryłami; nie przyjęto jednej skali
modelarskiej dla samochodów i prawdziwej architektury. To mała dzielnica.

## Wymiary

| Element | Wymiar w makiecie |
| --- | --- |
| Płyta | 1000 × 1000 mm |
| Samochód | 60 × 28 × 25 mm |
| Jezdnie / dojazdy do parkingów | 70 / 80 mm, z poszerzeniem do alejki |
| Narożniki pętli | promień osi 130 mm |
| Rondo | średnica zewnętrzna 210 mm; wyspa Ø80 mm; pierścień 65 mm |
| Stanowisko | 76 × 44 mm |
| Alejka parkingowa | 140 mm |
| Rezerwa przed i za rzędami stanowisk | po 100 mm |
| Każdy parking, bez dojazdów | 292 × 420 mm |
| Każdy dom D1–D4 | 70 × 60 mm |
| Praca W / policja K | po 55 × 60 mm |
| Sklep S / szpital H | po 75 × 65 mm |

Dwa moduły parkingowe zajmują **0,24528 m²**, czyli 24,5% płyty, bez zewnętrznych
dojazdów. Same stanowiska to 0,06688 m². Nie zmniejszono auta wraz z płytą.

## Flota i korzystanie z parkingów

Propozycja: 18 aut ogólnych + karetka (miejsce 15) + radiowóz (20).
Na mapie pokazano wszystkie 20 obrysów aut w rzeczywistej proporcji do płyty.
Każde stoi w osobnym miejscu; żadne nie stoi w drugim rzędzie.

**20 miejsc dla 20 aut oznacza brak zapasu podczas pełnego postoju.**
Do zmiany parkingu przy pełnym obłożeniu potrzebne będą skoordynowane wyjazdy
zwalniające miejsca; wyjazd jednego auta nie tworzy miejsca u celu.
Cel i dojazd trzeba rezerwować. Przy proponowanych 4–6 autach w ruchu zwolnione
stanowiska umożliwią zmianę celów, ale nie gwarantują miejsca w każdym parkingu.
4–6 aut to punkt startowy prób, nie zmierzona przepustowość.

Proponowana reguła manewrowania: jedno poruszające się auto na parking wraz
z dojazdami, cofanie na stanowisko, wyjazd przodem. Jednokierunkowość alejki
dotyczy jazdy przelotowej; nie zabrania cofania podczas parkowania.

## Kontrola i ograniczenia

Sprawdzono statyczne obrysy: budynki, stanowiska, auta i jezdnie mieszczą się
na płycie. Budynki nie nachodzą na nawierzchnie; najmniejsza przerwa wynosi
15 mm, bez przyszłych chodników. Zaparkowane auta mają po 8 mm do granic
stanowiska, czyli 5 mm po dodaniu roboczego marginesu obrysu 3 mm.
Sprawdzono graf kierunków: każdy parking i odcinek sieci ma drogę powrotu do
pozostałych. To kontrola połączeń, nie kinematyki samochodu.

Na izolowanym okręgu ronda, przy R70 tylnej osi, odległości przodu od tylnej
osi 42,5 mm i marginesie 3 mm, zewnętrzny promień obwiedni wynosi
`sqrt((70 + 14 + 3)^2 + (42,5 + 3)^2) = 98,18 mm`.
Pozostaje 6,82 mm do krawędzi i 13 mm do wyspy. Na izolowanym narożniku pętli
analogiczny zapas zewnętrzny wynosi 11,12 mm. Próbkowanie osi środkowego skrótu
daje minimalny promień około 273 mm. Wyniki nie obejmują przejść między odcinkami.

Nie sprawdzono pełnych manewrów parkowania w nowym układzie, wlotów i wylotów
ronda, skrętów skrzyżowań, faz sygnalizacji, dojść pieszych, przejść, słupków,
latarni ani brył dachów. Znaki i sygnalizatory pokazują reguły, nie sprawdzone
lokalizacje fizycznych słupków. Wynik 80 manewrów TR-02 nie przenosi się
automatycznie na CT-01. R70 i dokładność prowadzenia wymagają próby na aucie.
To nie są pliki wykonawcze ani modele do druku 3D.

## Wpływ na lokalizację kamerą

Dla kwadratowej płyty w kadrze 3840 × 2160 ogranicza nas wysokość obrazu:
idealnie `1000 / 2160 = 0,463 mm/piksel`. Znacznik 24 mm zajmie około 52 piksele.
Dla 1920 × 1080: 0,926 mm/piksel i około 26 pikseli. To rachunek dla
prostopadłego widoku bez marginesu kadru, nie specyfikacja konkretnej kamery
ani dowód dokładności 1–3 mm. Jest około 2,1 razy korzystniej liniowo niż dla
wysokości 2100 mm starej płyty. Kalibracja, ostrość, rozmycie, wysokość dachów
i zasłanianie nadal mają znaczenie. Nie zmieniono budżetu lokalizacji 1000 PLN
ani nie zatwierdzono zakupu kamery.

Następny krok: ocena układu, pełna kontrola torów manewrowych i korekty wlotów.
Dopiero później chodniki i szczegóły zabudowy.
