# Dane: co bierzemy i dlaczego

Status: **zatwierdzone 2026-12-14**, otwarta zostaje geografia (współrzędne). Szczegóły techniczne (id zmiennych, zakresy lat) są w `notes/bdl_zmienne.md`.

## Jak wygląda zbiór

- Jeden wiersz to jeden powiat. Wszystkich powiatów jest 380 (314 ziemskich i 66 miast na prawach powiatu).
- Jeden rok przekroju: **2024**, bo to ostatni rok, w którym są wszystkie kandydackie cechy.
  - Trzy tematy kończą się na 2024: kapitał zagraniczny, nakłady inwestycyjne, produkcja sprzedana. Reszta ma też 2025.
- Źródło: Bank Danych Lokalnych GUS.

## Zmienna objaśniana

**Przeciętne miesięczne wynagrodzenie brutto w powiecie [zł]** (BDL id `64428`, lata 2002-2025).

- Haczyk: GUS nie liczy tu firm do 9 pracujących. To trzeba napisać w raporcie.
- Odrzucona alternatywa: wynagrodzenia z badania "Rozkład wynagrodzeń". Ta seria ma dane miesięczne tylko za 2024-2026, więc jest za krótka i za świeża.

## Kandydaci na cechy

Pogrupowaliśmy ich według hipotezy, którą każda grupa sprawdza.

| Grupa | Hipoteza | Cechy |
|---|---|---|
| Struktura gospodarki | Przemysł i duże firmy płacą więcej niż rolnictwo | % pracujących w rolnictwie / przemyśle / usługach, firmy 50+ na 10 tys. mieszk., kapitał zagraniczny na mieszk., nakłady inwestycyjne na mieszk., produkcja sprzedana przemysłu na mieszk. |
| Rynek pracy | Gdzie brakuje pracy, tam płace są niższe | stopa bezrobocia, bezrobotni na 1 ofertę pracy |
| Przedsiębiorczość | Więcej firm oznacza większą konkurencję o pracownika | podmioty REGON na 10 tys. ludności |
| Urbanizacja | Miasta płacą więcej | % ludności w miastach, gęstość zaludnienia, flaga "miasto na prawach powiatu" |
| Demografia | Młodsza ludność i napływ ludzi idą w parze z wyższymi płacami | % w wieku produkcyjnym, mediana wieku, saldo migracji, przyrost naturalny |
| Kapitał ludzki | Wykształcenie podnosi płace | % ludności z wyższym wykształceniem (NSP 2021), studenci |
| Infrastruktura i inne | | samochody na 1000 mieszk., lekarze na 10 tys., noclegi turystyczne na 1000 mieszk., emisja zanieczyszczeń z zakładów |

Część cech BDL podaje w liczbach bezwzględnych (np. liczba studentów, pracujących w sektorach). Takie cechy przeliczymy sami na mieszkańca albo na udział w ogóle.

## Decyzje (2026-12-14)

1. **Bierzemy tylko rok 2024.**
2. **Pomijamy cechy "skutkowe"**: dochody z PIT na mieszkańca, ceny mieszkań, pomoc społeczna. Uzasadnienie jest w `docs/eda_rejestr.md`.
3. **Miasta na prawach powiatu zostają w zbiorze** i dostają flagę `miasto_npp`. Model ma przewidywać też dla nich, więc jak je traktować, ustalimy w EDA.
4. **Dodajemy geografię**: województwo i podregion (z BDL).

## Otwarte

- **Współrzędne i odległość od dużego miasta.** BDL ich nie ma, więc trzeba zewnętrznego źródła. Opcje:
  - centroidy powiatów z granic GUGiK (PRG),
  - geokodowanie siedzib powiatów.
