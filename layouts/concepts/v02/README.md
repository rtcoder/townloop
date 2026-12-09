# Townloop — wariant 02, dojazdy

Data: 2026-12-09. Status: koncepcja do oceny, bez implementacji programu.

Obraz: [townloop-plan-v02.png](townloop-plan-v02.png).

Baza: [wariant 01](../v01/README.md), którego ogólny układ użytkownik ocenił
pozytywnie. Zlecona zmiana: połączyć każdy dom i parking z ulicą, zachowując
rozmieszczenie głównych funkcji i sieć ulic.

## Połączenia przedstawione na rzucie

| Cel | Połączenie z ulicą |
| --- | --- |
| D1 — północny zachodni dom na osiedlu Zachód | Własny podjazd do północnej obwodowej |
| D2 — północny wschodni dom na osiedlu Zachód | Własny podjazd do północnej obwodowej |
| D3 — południowy dom na osiedlu Zachód | Własny podjazd do zachodniej części poziomego łącznika |
| D4 — północny zachodni dom na osiedlu Wschód | Własny podjazd do północnej obwodowej |
| D5 — północny wschodni dom na osiedlu Wschód | Własny podjazd do północnej obwodowej |
| D6 — południowy dom na osiedlu Wschód | Własny podjazd do wschodniej części poziomego łącznika |
| Warsztat i sklep | Wspólny plac z miejscami poza przejazdem, wyjazd na południową obwodową |
| Szpital i policja | Połączone place i wspólny przejazd, wyjazd na wschodnią obwodową |

Szary oznacza dojazd lub plac dla pojazdów; kremowy — drogę pieszą. Na przecięciu
z chodnikiem dojazd musi mieć czytelne połączenie z jezdnią. Przy parkingach potrzebny
jest osobny pas manewrowy; zaparkowane auto nie może blokować jedynego wyjazdu.
Podjazdy przy domach mogą wymagać cofania — nie zakładamy zawracania na każdej posesji.

## Odbiór rysunku

Sprawdzenie polega na wizualnym prześledzeniu połączenia od każdego z sześciu domów,
garażu warsztatu i parkingów do sieci ulic. Nie jest testem przejazdu rzeczywistego
samochodzika: szerokości, promienie skrętu i obrysy manewrów wymagają docelowych
gabarytów pojazdów. Rzut pozostaje poglądowy, a liczba miejsc nie jest jeszcze
bilansem postojowym dla całej floty.

Wynik przeglądu wizualnego: D1–D6 mają ciągłe szare podjazdy do jezdni; wspólny
plac warsztatu i sklepu łączy się z południową obwodową, a parkingi szpitala
i policji z jej wschodnią częścią. Zjazdy są odróżnione od dróg pieszych.

Wersja 01 pozostaje zachowana. Obraz jest edycją przez wbudowane `image_gen`;
instrukcja edycji: [generation-prompt.txt](generation-prompt.txt).
