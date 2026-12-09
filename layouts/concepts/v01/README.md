# Townloop — pierwszy rzut koncepcyjny

Data: 2026-12-09. Status: **propozycja do oceny i poprawiania przez użytkownika**.

Obraz: [townloop-plan-v01.png](townloop-plan-v01.png).
Prompt generowania: [generation-prompt.txt](generation-prompt.txt).

## Cel

Prosty obraz PNG pokazujący rozmieszczenie miasta przed wyborem silnika i pisaniem
programu. Docelowo rozmieszczenie w aplikacji i na makiecie ma odpowiadać sobie 1:1.
Obraz jest pomocą do uzgodnienia układu, nie mapą symulacji ani rysunkiem wykonawczym.

## Założenia wariantu

- Kwadratowa plansza około 100 × 100 cm.
- Zamknięta obwodowa pętla, połączenie wschód–zachód i północ–południe.
- Cztery kwartały; centralne skrzyżowanie ze światłami i przejściami.
- Północ: dwa zespoły po trzy domy, ogródki, podjazdy i mała zieleń.
- Południowy zachód: niski warsztat jako miejsce pracy, sklep i parking.
- Południowy wschód: mały szpital i komisariat z parkingami/dojazdami.
- Proponowane pierwszeństwo na obwodzie. STOP na północnym i południowym włączeniu
  pionowego łącznika; ustąp na końcach poziomego łącznika.
- Kilka narysowanych aut ilustruje ruch i parkowanie. Cała flota projektu nadal
  wynosi około 20–30 pojazdów; obraz nie jest bilansem wszystkich miejsc postojowych.

## Sposób wykonania i ograniczenia

Wygenerowany obraz przez wbudowane `image_gen`; prompt opisuje rzut prostopadły,
topologię, funkcje budynków i oznakowanie. Nie jest to obliczeniowo wyznaczona geometria.
Piktogramy znaków i świateł pokazują intencję sterowania; przed symulacją trzeba
przypisać każdy znak, linię zatrzymania i sygnał do konkretnego wlotu/pasa.

Wymiary ulic, promienie skrętu, odstępy, skala budynków, podjazdy i liczba parkingów
wymagają dopracowania po doborze gabarytów pojazdów. Rozmieszczenie na obrazku nie
potwierdza jeszcze wykonalności mechaniki na planszy 1 × 1 m.
Rysunek jest poglądowy: jego proporcje nie są podstawą pomiarów, a oznaczenia
100 × 100 cm dotyczą docelowej planszy. Dojazdy do wszystkich parkingów i domów
trzeba jednoznacznie połączyć z pasami ruchu w następnym projekcie geometrycznym.

## Następny krok

Ocenić liczbę ulic i kwartałów oraz rozmieszczenie funkcji. Poprawiać wariant na
podstawie uwag użytkownika, zachowując poprzednie wersje. Po akceptacji układu
zapisać wspólne współrzędne, rozmiary, orientacje i identyfikatory elementów; na tej
podstawie przygotować rzeczywistą mapę cyfrową oraz plan rozmieszczenia na makiecie.
