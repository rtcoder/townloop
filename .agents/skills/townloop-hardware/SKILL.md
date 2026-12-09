---
name: townloop-hardware
description: Use when working on Townloop vehicle electronics, board firmware, motor control, lighting, power, wiring, BOM, device communication, localization, or calibration. Not for simulation-only traffic logic.
---

# Townloop — elektronika i sterowanie

## Punkt wejścia

Przeczytaj [AGENTS.md](../../../AGENTS.md), [opis projektu](../../../docs/PROJECT.md),
[decyzje](../../../docs/DECISIONS.md) i [stan](../../../docs/STATUS.md).
Sprawdź istniejące `hardware/`, `firmware/` i `layouts/`, jeśli już powstały.
Uno, Raspberry Pi i prawdopodobne Nano BLE to inwentarz do zweryfikowania,
nie zatwierdzona konfiguracja sprzętu. Nie zakładaj modelu Pi, odmiany Nano,
protokołu radiowego ani mechaniki prowadzenia aut.

## Dobór i prototyp

Najpierw określ gabaryty pojazdu, sposób prowadzenia, napęd, pomiar położenia,
zasilanie i cel pierwszego testu. Przy brakach przygotuj warianty i listę potrzebnych
pomiarów; nie przedstawiaj warunkowej listy części jako zweryfikowanych zakupów.

Parametry konkretnej płytki, silnika, sterownika i modułu sprawdzaj w aktualnych
dokumentacjach producentów. Dołącz źródło i rewizję. Porównaj napięcia, poziomy
logiczne, obciążalność, prąd rozruchowy/zatrzymania, interfejsy i dostępne piny.
Przed rekomendacją zasilania zsumuj obciążenia dla uzasadnionego przypadku
jednoczesnej pracy; auta zaparkowane także mogą pobierać energię.
Obciążenia napędów prowadź przez odpowiednie sterowniki, nie bezpośrednio przez GPIO.

Prototypuj jeden pojazd: zakręt, zatrzymanie, pomiar położenia i przejazd przez
skrzyżowanie. Wynik tego testu poprzedza zakupy całej floty oraz docelową płytkę.

## Kontrakt urządzenia — dopasuj do wybranej łączności

| Obszar | Wymagane ustalenia |
| --- | --- |
| Tożsamość | Wersja protokołu, identyfikator urządzenia i sesji |
| Polecenie | Identyfikator/sekwencja, jednostki, zakres, ważność polecenia |
| Potwierdzenie | Przyjęcie lub odrzucenie oraz osobno stan wykonania i błąd |
| Telemetria | Pomiar pozycji, czas/wiek, jakość pomiaru, stan napędu i zasilania |
| Ponowienie | Zachowanie duplikatów, starych i przestawionych wiadomości |
| Awaria | Lokalny timeout, zatrzymanie, restart i warunki wznowienia |

Przykład: polecenie jazdy wygasa bez odnowienia. Lokalny sterownik przechodzi
do ustalonego stanu zatrzymania; opóźniona wiadomość sprzed restartu nie uruchamia
auta ponownie. Dobierz timeout z pomiarów opóźnienia i drogi hamowania, zamiast
wpisywać arbitralną wartość do projektu. ACK odbioru nie dowodzi osiągnięcia pozycji.

## Wynik i odbiór

Przy projekcie dostarcz schemat/netlistę, pinout, bilans zasilania, BOM
(dokładny wariant, liczba, parametry zamienników), kontrakt komunikacji i procedurę
kalibracji. Przy firmware dodaj odtwarzalny build, target płytki i instrukcję wgrywania.
Zapisz układ współrzędnych i przeliczenie pomiarów na mapę.

Sprawdź adekwatnie: utratę łączności, przeterminowany pomiar, duplikat komendy,
restart sterownika i brak oczekiwanego ruchu. Oddziel wynik symulacji lub analizy
od pomiaru na stole. Bez dostępu do sprzętu oznacz test fizyczny jako niewykonany.
Dokumentuj wynik w `hardware/` lub `firmware/`, a decyzje w `docs/DECISIONS.md`.
Przy dodawaniu plików do dystrybucji zaktualizuj kontrakt komponentów wydania.
