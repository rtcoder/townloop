---
name: townloop-simulation
description: Use when planning, implementing, testing, or diagnosing Townloop traffic, routing, residents, daily schedules, traffic lights, incidents, or the simulation-to-hardware boundary. Not for unrelated web UI changes.
---

# Townloop — symulacja miasta

## Punkt wejścia

Przeczytaj [AGENTS.md](../../../AGENTS.md), [opis projektu](../../../docs/PROJECT.md),
[decyzje](../../../docs/DECISIONS.md) i [stan](../../../docs/STATUS.md).
To źródła zatwierdzonego zakresu. Poniższe kryteria pomagają projektować i sprawdzać
symulację; nie oznaczają wyboru silnika, języka ani zatwierdzenia całej architektury.
Przy planowaniu przygotuj specyfikację scenariusza, przy implementacji najpierw
odszukaj istniejący model i komendy testowe. Nie zakładaj, że symulator już istnieje.

## Model i granice

- 20–30 pojazdów to **cała flota**, obejmująca zaparkowane auta. Mieszkaniec,
  samochód i podróż są różnymi pojęciami; nie twórz nowego auta przy każdym wyjeździe.
- Rozdziel trasowanie po sieci drogowej od wykonywania manewrów: odstępów,
  pierwszeństwa, faz sygnalizacji, zajętości skrzyżowań i parkingów.
- Dla najkrótszej trasy licz długość; dla najszybszej prognozowany czas przejazdu
  oraz oczekiwania. Określ świeżość danych, moment przeliczenia i minimalną korzyść
  zmiany trasy, żeby auta nie oscylowały między objazdami.
- Proponuj stały krok symulacji i zegar niezależny od renderowania. Rozróżniaj czas
  symulacji, przyspieszony rytm dnia i czas rzeczywistego sterowania sprzętem.
- Zdarzenie kolizji ma cykl: zgłoszenie, blokada, przydział patrolu, dojazd, obsługa,
  udrożnienie. Mandat wynika z reguły wykroczenia w scenariuszu, nie z samej kolizji.
- Adapter sprzętowy oddziela polecenie od pomiaru i potwierdzenia. W symulacji
  przewiduj opóźnienie lub utratę potwierdzenia; fizycznego zderzenia nie potrzeba
  do odtworzenia logicznej blokady drogi.

## Kontrakt scenariusza

| Zapisz | Po co |
| --- | --- |
| Wersja mapy, commit, seed, krok czasu, jednostki | Odtwarzanie przebiegu |
| Flota, parkingi, harmonogramy, źródła ruchu | Kontrola liczby i podróży |
| Topologia, sygnały, blokady, momenty zdarzeń | Jednoznaczne warunki testu |
| Polityka tras i oczekiwane wyniki | Oddzielenie błędu od zmiany modelu |
| Czasy podróży, kolejki, ukończone podróże, zakleszczenia | Ocena zachowania |

Dobierz kontrole do zmiany: brak nakładania aut poza scenariuszem kolizji,
zachowanie liczebności floty, poszanowanie świateł, wolne miejsce za skrzyżowaniem,
obsługa braku trasy. Powtórz ten sam scenariusz z tym samym ziarnem i przy różnych
FPS; porównuj stan po równym czasie/kroku symulacji, nie po równej liczbie klatek.
Nie uznawaj samej płynnej animacji za potwierdzenie poprawności ruchu.

Przykład kontrolny dla jednego auta: droga A 100 m, prędkość 5 m/s, oczekiwanie
80 s daje 100 s; droga B 160 m bez oczekiwania daje 32 s. Najkrótsza wybiera A,
najszybsza B. To nie jest oczekiwany czas całej floty, która może tworzyć nowe kolejki.

## Wynik pracy

Zwróć zmianę modelu lub specyfikację scenariusza, wynik kontroli i otwarte decyzje.
Zapisz ustalenia w dokumentacji projektu; dane i testy w istniejących obszarach
implementacji, tworząc `layouts/` lub `packages/` dopiero przy rzeczywistej potrzebie.
