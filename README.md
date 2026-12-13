# townloop
A living miniature town — from digital simulation to a physical model.

Małe miasteczko z rytmem dnia, ruchem samochodów i obsługą zdarzeń.
Najpierw symulacja webowa, potem fizyczna makieta około 1 × 1 m.

**Etap: projektowanie i infrastruktura.** Aplikacja i firmware jeszcze nie istnieją.

- [Opis projektu](docs/PROJECT.md)
- [Aktualna mapa: CT-04, kontrola dojazdów i skrętów](layouts/concepts/compact-town/v04/README.md)
- [Decyzje](docs/DECISIONS.md) i [stan prac](docs/STATUS.md)
- [Instrukcje dla agentów](AGENTS.md)
- [Propozycje skilli](docs/SKILLS.md)
- [Publikacja i zawartość wydań](docs/RELEASING.md)
- [Strona projektu](https://rtcoder.github.io/townloop/) i [wydania](https://github.com/rtcoder/townloop/releases)

Wymagania narzędzi repozytorium: Python 3.10+ i Git. Stos właściwej aplikacji
zostanie wybrany osobno.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/package_release.py --version local-check
```

Pages publikuje `site/` po pushu do `main`. Każdy wypchnięty tag uruchamia
pakowanie wydania. Obecne paczki są rozwojowe i jawnie wymieniają brakujące
komponenty; nie zawierają jeszcze gotowego produktu.
