# Townloop — wariant 03, pojemność parkingów

Data: 2026-12-09. Status: mapa koncepcyjna do oceny; bez programowania.

Obraz: [townloop-plan-v03.png](townloop-plan-v03.png).
Instrukcje edycji: [generation-prompts.txt](generation-prompts.txt).

## Sprawdzenie wariantu 02

Na [poprzednim rzucie](../v02/README.md) wydzielono 4 miejsca przy warsztacie/sklepie
oraz 4 przy szpitalu/policji. Przydomowe podjazdy nie miały spójnej numeracji
i jednoznacznego bilansu. Nie można liczyć powierzchni dojazdu jako kolejnego miejsca.
Nawet hipotetyczne 2 miejsca przy każdym z 6 domów dawałyby z tymi parkingami
tylko 20 miejsc. Wariant 02 nie potwierdzał więc pojemności dla 30 aut.

## Bilans wariantu 03

| Obszar | Identyfikatory | Liczba | Przeznaczenie |
| --- | --- | ---: | --- |
| D1 | 01–02 | 2 | Ogólne/przydomowe |
| D2 | 03–04 | 2 | Ogólne/przydomowe |
| D3 | 05–06 | 2 | Ogólne/przydomowe |
| D4 | 07–08 | 2 | Ogólne/przydomowe |
| D5 | 09–10 | 2 | Ogólne/przydomowe |
| D6 | 11–12 | 2 | Ogólne/przydomowe |
| Warsztat i sklep | 13–24 | 12 | Ogólne |
| Szpital | 25–30 | 6 | 4 ogólne, 29–30 służbowe |
| Policja | 31–34 | 4 | 2 ogólne, 33–34 służbowe |
| **Razem** | **01–34** | **34** | **30 ogólnych + 4 służbowe** |

Miejsca służbowe są częścią sumy 34, nie dodatkowym zapasem liczonym drugi raz.
Nie ustalono jeszcze liczby pojazdów poszczególnych służb. Rezerwacja tych miejsc
nie oznacza dodania nowych samochodów do floty.

| Zaparkowana flota łącznie | Wolne miejsca łącznie |
| ---: | ---: |
| 20 | 14 |
| 25 | 9 |
| 30 | 4 |

Wolne miejsca mogą mieć ograniczone przeznaczenie: przy 30 autach ogólnych wszystkie
30 miejsc ogólnych są zajęte, a pozostają 4 służbowe. Nie jest to wówczas elastyczny
zapas dla kolejnych prywatnych aut. Jeśli flota zawiera pojazdy służbowe, odpowiednia
część miejsc ogólnych pozostanie wolna. Bilans dotyczy całego miasta, nie możliwości
zaparkowania wszystkich samochodów jednocześnie pod jednym budynkiem.

## Przejazdy i manewry

- Przy domach miejsca stoją obok siebie, nie jedno za drugim. Każde ma otwierać się
  na pusty plac manewrowy połączony z ulicą, bez przejazdu przez sąsiednie stanowisko.
- Warsztat/sklep: dwa rzędy po 6 stanowisk, alejka pomiędzy nimi, wjazd od poziomego
  łącznika i wyjazd na południową obwodową. Dojazd do bramy warsztatu nie jest miejscem.
- Szpital/policja: dwa rzędy po 5 stanowisk, wspólna alejka, wjazd od wschodniej
  obwodowej i wyjazd na południową. Kolory rozróżniają funkcję, nie dwa osobne parkingi.
- Strzałki pokazują proponowany jednokierunkowy przejazd przez duże parkingi.
  Poszerzenia przy końcach rzędów pozostają puste; nie są dodatkowymi stanowiskami.
- Ulice, przejścia, zjazdy, alejki i przedpole bramy nie służą do parkowania.
- Kontrola połączeń zakłada wszystkie pozostałe stanowiska zajęte: z żadnego
  miejsca nie trzeba usuwać sąsiedniego auta, aby dostać się do alejki.

Manewr cofania może chwilowo wstrzymać przejazd w alejce. Projekt usuwa przyczyny
stałego zastawienia wyjazdów; sam obraz nie dowodzi braku wszystkich zatorów.
Pełny parking nie może przyjmować kolejnych aut do oczekiwania na ulicy — potrzebna
będzie informacja o zajętości i wybór innego miejsca w późniejszym modelu ruchu.
To wymaganie do przyszłej symulacji, nie implementacja w tym etapie.

## Granice weryfikacji

Numeracja pozwala policzyć stanowiska, a rzut ocenić ciągłość przejazdów. Nie znamy
jeszcze wymiarów samochodzików, możliwości cofania ani minimalnego promienia skrętu.
Wybór napędu/prowadzenia może wymagać zmiany sposobu parkowania. Do potwierdzenia
wykonalności na 1 × 1 m potrzebny będzie wymiarowany plan i obrys manewru konkretnego
pojazdu przy zajętych sąsiednich miejscach. Piktogramy i perspektywa dachów nie są
podstawą pomiaru odległości.

Zachowano poprzednie wersje. Obraz powstał przez edycję wbudowanym `image_gen`.

## Wynik przeglądu końcowego

- Ręcznie sprawdzono na wybranym obrazie komplet numerów 01–34: 6 par przydomowych,
  2 rzędy po 6 miejsc na zachodzie i 2 rzędy po 5 na wschodzie. Brak podwójnego
  liczenia czterech kolorowo oznaczonych stanowisk służbowych.
- Pierwszy wynik generowania miał zbyt małe przedpola przy D3/D6, wąskie alejki
  i niewygodny dojazd do warsztatu. W końcowej edycji powiększono te powierzchnie,
  a bramę warsztatu przeniesiono na stronę otwartego północnego placu parkingu.
- Prześledzono wyjazd z par przydomowych i obu rzędów każdego parkingu bez
  wykorzystania sąsiedniego stanowiska jako przejazdu. Kontrola jest wizualna;
  nie przeprowadzono fizycznej próby ani obliczeniowej analizy obrysu pojazdu.
