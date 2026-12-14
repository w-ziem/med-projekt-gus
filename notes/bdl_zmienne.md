# BDL: zmienne kandydackie (notatki robocze)

Pełne listy zmiennych tematów z shortlisty: `data/raw/bdl_variables.json` (z `src/bdl_variables.py`).
Zakres lat sprawdzony na 1 powiecie (`data/by-variable/{id}?unit-level=5&page-size=1`), stan 2026-12-14.
`totalRecords` 381/382 zamiast 380 oznacza historyczne jednostki (zmiany podziału). Trzeba je odfiltrować przy budowie zbioru.

| id | temat | zmienna | lata | uwagi |
|---|---|---|---|---|
| 64428 | P2497 | przeciętne miesięczne wynagrodzenie brutto [zł] | 2002-2025 | TARGET; bez firm do 9 pracujących |
| 64429 | P2497 | wynagrodzenie w relacji do średniej krajowej (PL=100) | | alternatywny target, usuwa efekt roku |
| 1749925.. | P4609 | wynagrodzenie wg "Rozkład wynagrodzeń", miesięczne | 2024-2026 | 72 zmienne: 12 mies. x (zamieszkanie/siedziba) x płeć; odrzucone |
| 60270 | P2392 | stopa bezrobocia rejestrowanego [%] | 2004-2025 | |
| 1702029 | P4334 | bezrobotni na 1 ofertę pracy | 2020-2025 | |
| 1725160-1725164 | P4411 | % pracujących w sekcjach A / B-E / F / G-N,R-U / O-Q | 2022-2025 | |
| 1735399-1735402 | P4509 | pracujący wg sektora (ogółem/rolniczy/przemysłowy/usługowy) [osoby] | 2023-2025 | wg miejsca zamieszkania |
| 60530 | P2419 | podmioty REGON na 10 tys. ludności | 2002-2025 | |
| 634127, 634128 | P3800 | podmioty 250-999 / 1000+ na 1000 mieszk. | 2010-2025 | ODRZUCONE: zaokrąglone do 0,1 (attr 7) |
| 634131 | P2419 | podmioty 50+ pracujących na 10 tys. mieszk. | 2024 ok | używane zamiast 250+ |
| 395390 | P3296 | kapitał zagraniczny na 1 mieszk. w wieku prod. [zł] | 2011-2024 | |
| 397832 | P2755 | nakłady inwestycyjne w przedsiębiorstwach na 1 mieszk. [zł] | 2008-2024 | |
| 148608 | P2321 | produkcja sprzedana przemysłu na 1 mieszk. (PKD 2007) [zł] | 2005-2024 | tylko podmioty >9 pracujących |
| 63367 | P2463 | % ludności w miastach (rok) | 2005-2025 | |
| 60559 | P2425 | ludność na 1 km2 | 2002-2025 | |
| 1725015 | P2425 | wskaźnik urbanizacji [%] | ? | niesprawdzone lata |
| 60566 | P2427 | % w wieku produkcyjnym | 2002-2025 | |
| 60562 | P2426 | poprodukcyjni na 100 w wieku prod. | 2002-2025 | |
| 746289 | P3814 | mediana wieku | 2018-2025 | |
| 450551 | P3428 | przyrost naturalny na 1000 | 2002-2025 | |
| 202545 | P1356 | saldo migracji międzypowiatowych [osoby] | 1999-2025 | przeliczyć na 1000 mieszk. |
| 1671256, 1671257 | P4315 | NSP 2021: ludność 13+ ogółem / z wyższym [osoby] | 2021 | tylko 2021; udział = 1671257/1671256 |
| 377822 | P3226 | studenci ogółem [osoby] | 2012-2025 | przeliczyć na mieszk.; 0 w wielu powiatach |
| 60505 | P2410 | dochody budżetu powiatu na 1 mieszk. [zł] | 2002-2025 | |
| 149128 | P2627 | dochody gmin z udziału w PIT na 1 mieszk. [zł] | 2009-2025 | LEAKAGE: pochodna płac |
| 396245 | P3314 | środki UE na 1 mieszk. [zł] | 2010-2025 | |
| 633692 | P3788 | średnia cena 1 m2 lokali (rynek) [zł] | 2010-2025 | skutek płac, raczej nie jako cecha |
| 60573 | P2430 | pow. użytkowa mieszkania na 1 osobę [m2] | 2002-2025 | |
| 747060 | P3820 | mieszkania oddane na 1000 ludności | 2002-2025 | |
| 60533 | P2420 | samochody osobowe na 1000 ludności | 2009-2025 | |
| 454185 | P3173 | lekarze na 10 tys. ludności | 2010-2025 | UWAGA: jednostka w API "osoba", ale to już wskaźnik na 10 tys. |
| 60300 | P2396 | miejsca noclegowe na 1000 ludności | 2002-2025 | |
| 2090 | P1651 | emisja zanieczyszczeń gazowych z zakładów [t/r] | 1998-2025 | przeliczyć na km2 lub mieszk. |
| 458700 | P3540 | zasięg pomocy społecznej [%] | 2009-2025 | skutek płac |
| 1509 | P1651 | emisja zanieczyszczeń gazowych bez CO2 [t/r] | 2024 ok | używane zamiast 2090 |
| 1645341 | P2425 | ludność w tysiącach | 2024 ok | mianownik wskaźników |
| 2018 | P1410 | powierzchnia [km2] | 1998-2025 | |

Odrzucone przy przeglądzie:
- P4457 (756 zmiennych, miesięcznie, sekcje PKD x płeć): za szczegółowe, P4411 daje udziały wprost.
- P2915 (opłata eksploatacyjna): niszowe, tylko gminy górnicze.
