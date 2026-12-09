# Rejestr decyzji

## 2026-12-08 — wymagania użytkownika

- Nazwa repozytorium: `townloop`, utworzone i podpięte do rozmowy.
- Najpierw wersja cyfrowa; później makieta około 1 × 1 m ze wspólnym rdzeniem.
- 20–30 aut to cała flota, nie liczba pojazdów jednocześnie w ruchu.
- Agent może samodzielnie commitować i pushować; każda zakończona zmiana
  ma zostać zachowana w Git.
- Istotne ustalenia muszą być zapisywane w repozytorium i dostępne z `AGENTS.md`.
- Pages: publikacja po pushu do `main`; użytkownik ustawił źródło GitHub Actions.
- Releases: tworzone po pushu tagu; docelowo aplikacja, firmware, dane makiety,
  druk 3D, schematy i pełna instrukcja uruchomienia w jednej dystrybucji.
- Katalogi nowych dziedzin tworzymy dopiero, gdy są potrzebne.

## 2026-12-08 — wybory organizacyjne asystenta w ramach zlecenia

- `docs/` przechowuje pamięć projektu, `site/` pliki publikowane przez Pages.
- `AGENTS.md` używa standardowej nazwy wielkimi literami.
- Testy i pakowanie infrastruktury używają Python 3 ze standardową biblioteką;
  nie przesądza to języka przyszłej aplikacji ani firmware'u.
- Wczesne tagi tworzą prerelease z jawną listą braków. Dopiero kompletna,
  sprawdzona dystrybucja może być wydaniem stabilnym.
- Prerelease nie zastępuje wymogu kompletności docelowego produktu.

## 2026-12-09 — skille projektowe na zlecenie użytkownika

- Utworzyć `townloop-simulation`, `townloop-hardware`, `townloop-fabrication`
  i `townloop-release` w `.agents/skills/`, zapisać commit i push.
- Po przygotowaniu skilli wracamy do planowania miasta; to zlecenie nie obejmuje
  rozpoczęcia implementacji symulatora ani wyboru technologii.
- Wybór organizacyjny asystenta: krótkie, samodzielne instrukcje z odnośnikami
  do istniejącej dokumentacji, bez dodatkowych pluginów, pustych szablonów
  i powielania narzędzi pakowania. Utrzymać katalog skilli w `docs/SKILLS.md`.

## 2026-12-09 — mapa przed programem

- Użytkownik zlecił pierwszy prosty rzut miasta w PNG/JPG do wspólnego poprawiania.
- Rozmieszczenie elementów w późniejszej aplikacji i fizycznej makiecie ma być takie
  samo. Po uzgodnieniu mapy potrzebne będzie jedno źródło geometrii i identyfikatorów
  elementów dla obu wersji; sam obraz koncepcyjny jeszcze nim nie jest.
- Dopiero po dopracowaniu mapy tworzymy program; platforma web/desktop pozostaje
  otwarta, aplikacja mobilna jest celem późniejszym.
- Wariant 01 asystenta: obwodowa pętla z dwoma łącznikami przez środek, sześć domów,
  warsztat, sklep, szpital i policja. Centralne skrzyżowanie z sygnalizacją,
  pozostałe włączenia z oznaczonym pierwszeństwem. To propozycja, nie zatwierdzony plan.

## 2026-12-09 — dojazdy w wariancie 02

- Użytkownik ocenił ogólny układ wariantu 01 jako sensowny i zlecił dopracowanie
  dojazdów do wszystkich domów i parkingów, aby samochody mogły wyjeżdżać na ulice.
- Nadal wyłącznie mapa, bez programowania. Zachować poprzednią wersję obrazu.
- Proponowany podział: cztery górne domy z podjazdami do północnej obwodowej,
  dwa dolne domy do poziomego łącznika; wspólny plac warsztatu i sklepu z wyjazdem
  na południe oraz połączone parkingi szpitala i policji z wyjazdem na wschód.
- Czytelne połączenie na rzucie nie jest jeszcze potwierdzeniem promieni skrętu
  i szerokości dla docelowych samochodzików.

## 2026-12-09 — pojemność i manewry w wariancie 03

- Użytkownik zlecił sprawdzenie miejsc dla całej floty 20–30 aut i dopracowanie
  przestrzeni manewrowej. Nadal wyłącznie mapa, bez programowania.
- Propozycja asystenta: 34 ponumerowane miejsca — po 2 przy każdym domu (12),
  12 przy warsztacie/sklepie, 6 przy szpitalu, 4 przy policji.
- W tej sumie są 4 miejsca służbowe (29, 30, 33, 34); pozostałe 30 jest ogólnych.
  Nie ustalono liczby pojazdów służbowych ani nie zwiększono floty.
- Duże parkingi mają otrzymać osobne wjazdy i wyjazdy oraz wolne alejki między
  rzędami; przy domach dwa niezależne stanowiska i plac manewrowy zamiast parkowania
  w szeregu. Zmniejszenie części zieleni i lokalne korekty budynków służą uzyskaniu miejsca.
- Pojemność całego miasta nie gwarantuje wolnego miejsca pod każdym celem podróży.
  Potwierdzenie fizycznych manewrów wymaga później gabarytów i promienia skrętu aut.
