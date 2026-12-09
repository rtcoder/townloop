---
name: townloop-fabrication
description: Use when creating or checking Townloop physical models, CAD sources, STL or 3MF exports, print tolerances, assembly fit, or model-to-layout dimensions. Not for purely decorative renders or generic game assets.
---

# Townloop — modele i druk 3D

## Punkt wejścia

Przeczytaj [AGENTS.md](../../../AGENTS.md), [opis projektu](../../../docs/PROJECT.md),
[decyzje](../../../docs/DECISIONS.md) i [stan](../../../docs/STATUS.md).
Sprawdź istniejące dane mapy, geometrię pojazdu i elektronikę, zanim utworzysz model.
Makieta około 1 × 1 m jest wymaganiem orientacyjnym; skala modelarska i tolerancje
nie zostały przez to ustalone. Nie wybieraj ich po cichu na podstawie wyglądu renderu.

## Specyfikacja części

| Zapisz przed eksportem | Zastosowanie |
| --- | --- |
| Identyfikator i rewizja, jednostka, skala, wymiary w mm | Zgodność modelu i wydruku |
| Osie, początek układu, położenie względem makiety | Spójny montaż i mapa |
| Funkcja, części współpracujące, mocowania | Weryfikacja spasowania |
| Technologia, materiał, wymagany luz | Dobór tolerancji |
| Orientacja, podpory i sposób montażu | Powtarzalny wydruk |

Jeśli jednostki, drukarka lub materiał są nieznane, przygotuj projekt parametryczny
i listę braków; oznacz go jako niezweryfikowany do druku. Przy ruchomym elemencie
ustal obrys podczas ruchu, promień skrętu, prześwit, dostęp do elektroniki oraz
miejsce na przewody i serwis. Bryła auta nie może być dopasowana wyłącznie do prostej ulicy.

## Kontrola geometrii i eksport

1. Sprawdź rzeczywiste wymiary i transformacje. Odróżnij skalowanie całej makiety
   od wymiarów elementów kupowanych: silniki, osie, śruby i płytki nie skalują się z domkami.
2. Sprawdź bryły/siatki: otwarte krawędzie, normalne, samoprzecięcia, grubość ścian
   i najmniejsze detale względem wybranej technologii. Zaznacz celowe oddzielne części.
3. Zachowaj edytowalne źródło CAD lub scenę oraz parametry. Eksportuj właściwy plik
   użytkowy STL/3MF, z jednostkami i rewizją opisanymi obok; sam render nie jest plikiem produkcyjnym.
4. Ponownie otwórz eksport i porównaj wymiary z projektem. Gdy dostępny jest slicer,
   sprawdź warstwy, orientację i podpory. Jeśli narzędzia brakuje, podaj niewykonany etap.
5. Dla spasowania przygotuj małą próbkę tolerancji przed wydrukiem całej serii.
   Wynik cyfrowej kontroli nie jest dowodem poprawnego wydruku lub montażu.

Przykład: koło o średnicy 6 mm i otwór 6,1 mm mają luz średnicowy 0,1 mm,
czyli 0,05 mm na stronę. To obliczenie, nie zatwierdzona tolerancja druku.
Jeśli liczby podano w nieznanych jednostkach, najpierw ustal ich znaczenie.

## Wynik pracy

Zapisz w `fabrication/` źródło, eksport, specyfikację wymiarów, instrukcję druku
i montażu oraz wynik kontroli. Dołącz pochodzenie/licencję zewnętrznych modeli.
Zgodność rewizji z mapą i sprzętem zapisz w danych projektu, a istotne wybory
w `docs/DECISIONS.md`. Do manifestu wydania trafiają faktyczne pliki użytkowe
i źródła, nie miniatury jako zamiennik modeli. Nie twórz pustych katalogów na zapas.
