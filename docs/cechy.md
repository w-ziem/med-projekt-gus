# Rejestr cech

Dla każdej kolumny zbioru: co mówi, jak ją liczymy w zbiorze i jak może wejść do modelu.
Id zmiennych BDL są w `notes/bdl_zmienne.md`.

## Jak budujemy zbiór

- `src/build_dataset.py` pobiera z GUS rok 2024 i zapisuje dwa pliki:
  - `data/interim/powiaty_2024_przed_czyszczeniem.csv`: surowe wartości z kodem GUS mówiącym, czemu czegoś brakuje.
  - `data/processed/powiaty_2024.csv`: gotowa tabela, 1 wiersz = 1 powiat.
- W tabeli trzymamy normalne, czytelne liczby. Logarytm, one-hot i skalowanie robimy dopiero w modelu, bo inaczej dane testowe "przeciekłyby" do treningu.

## Cechy

Typy:
- **ID**: identyfikator, nie wchodzi do modelu.
- **kat**: kategoria.
- **bin**: 0/1.
- **ciągła**: wartość liczbowa.
- **ciągła*** : liczona przez nas z liczby bezwzględnej.

| Kolumna | Typ | Co mówi | W zbiorze | W modelu (do decyzji po EDA) |
|---|---|---|---|---|
| `teryt` | ID | 4-cyfrowy kod powiatu, np. `1465` = Warszawa | `id[2:4] + id[7:9]` z id BDL, jako tekst | nie wchodzi |
| `nazwa` | ID | nazwa powiatu | z BDL | nie wchodzi |
| `wynagrodzenie` | ciągła | **target**, przeciętne wynagrodzenie brutto [zł] | wprost | możliwy log |
| `miasto_npp` | bin | miasto na prawach powiatu | `kind == 2` | wprost |
| `wojewodztwo` | kat | 16 województw | kod TERYT `id[2:4]` | one-hot (15 kolumn) |
| `podregion` | kat | 73 podregiony NUTS3 | `parentId` | raczej nie: ok. 5 powiatów na kategorię to za mało |
| `stopa_bezrobocia` | ciągła | % bezrobotnych rejestrowanych | wprost | wprost |
| `bezrobotni_na_oferte` | ciągła | ilu bezrobotnych przypada na 1 ofertę pracy | wprost | możliwy log |
| `pct_pracujacy_A`, `_BE`, `_F`, `_GNRU`, `_OQ` | ciągła | % pracujących w rolnictwie / przemyśle / budownictwie / usługach rynkowych / usługach publicznych | wprost; 9 ukrytych BE = 100 minus reszta | bez jednej kolumny (sumują się do 100) |
| `podmioty_na_10k` | ciągła | firmy w REGON na 10 tys. ludności | wprost | wprost |
| `firmy_50plus_na_10k` | ciągła | firmy z 50+ pracownikami na 10 tys. mieszk. | wprost | wprost |
| `kapital_zagr_na_mieszk` | ciągła | kapitał zagraniczny na mieszk. w wieku prod. [zł] | wprost | log |
| `inwestycje_na_mieszk` | ciągła | nakłady inwestycyjne firm na mieszk. [zł] | wprost | log |
| `produkcja_na_mieszk` | ciągła | produkcja sprzedana przemysłu na mieszk. [zł] | wprost | log |
| `pct_miasto` | ciągła | % ludności w miastach | wprost | wprost |
| `gestosc` | ciągła | osoby na km² | wprost | log (od ok. 20 do ok. 3500) |
| `pct_produkcyjny` | ciągła | % ludności w wieku produkcyjnym | wprost | wprost |
| `mediana_wieku` | ciągła | mediana wieku | wprost | wprost |
| `przyrost_nat_na_1000` | ciągła | przyrost naturalny na 1000 | wprost | wprost |
| `saldo_migracji_na_1000` | ciągła* | napływ minus odpływ na 1000 mieszk. | saldo / ludność × 1000 | wprost |
| `pct_wyzsze` | ciągła* | % osób 13+ z wyższym wykształceniem (NSP 2021) | wyższe / ogółem × 100 | wprost |
| `studenci_na_1000` | ciągła* | studenci uczelni w powiecie na 1000 mieszk. | studenci / ludność × 1000 | flaga `jest_uczelnia` |
| `dochody_powiatu_na_mieszk` | ciągła | dochody budżetu powiatu na mieszk. [zł] | wprost; dla miast brak (nie mają budżetu powiatu) | usuwamy |
| `ue_na_mieszk` | ciągła | środki UE gmin i powiatu na mieszk. [zł] | wprost | log |
| `pow_mieszk_na_osobe` | ciągła | m² mieszkania na osobę | wprost | wprost |
| `mieszkania_oddane_na_1000` | ciągła | nowe mieszkania na 1000 mieszk. | wprost | log |
| `samochody_na_1000` | ciągła | samochody osobowe na 1000 mieszk. | wprost | wprost |
| `lekarze_na_10k` | ciągła | lekarze na 10 tys. mieszk. | wprost | log |
| `noclegi_na_1000` | ciągła | turystyczne miejsca noclegowe na 1000 mieszk. | wprost | log |
| `emisja_na_km2` | ciągła* | emisja gazów z zakładów uciążliwych (bez CO₂) na km² [t] | emisja / powierzchnia | log1p |
| `ludnosc` | pomocnicza | liczba mieszkańców (mianownik do wskaźników) | wprost | raczej nie (dubluje `gestosc`) |
| `powierzchnia_km2` | pomocnicza | powierzchnia (mianownik) | wprost | nie |
| `lat`, `lon`, `odl_duze_miasto_km` | ciągła | położenie i odległość od dużego miasta | **otwarte**, źródło spoza BDL | wprost |

## Trudne momenty

1. **Brakujące dane nie są losowe.** GUS ukrywa liczby tam, gdzie jest mało firm (tajemnica statystyczna). Kapitału brakuje głównie w małych powiatach, a produkcji częściej w najlepiej płacących. Nie wolno ich po prostu wyrzucić.
2. **Zakładamy, że pensja liczona jest tam, gdzie się pracuje, a część cech tam, gdzie się mieszka.** Definicji GUS nie udało się potwierdzić. Przykład: ktoś mieszka pod Krakowem, a pracuje w Krakowie: jego pensja idzie do Krakowa, a jego wykształcenie do powiatu krakowskiego. Powiaty wokół dużych miast mogą przez to wyglądać dziwnie.
3. **Udziały sumują się do 100%.** Jeśli znasz % pracujących w 4 sektorach, znasz też piąty. Dla regresji to ta sama informacja dwa razy, więc jedną kolumnę wyrzucamy.
4. **Dużo zer.** Uczelnie są w kilkudziesięciu powiatach, w reszcie jest 0 studentów. Lepiej użyć flagi "jest uczelnia: tak/nie".
5. **Warszawa i duże miasta odstają** prawie we wszystkim. Zostają w zbiorze, ale sprawdzimy, jak bardzo psują model.
6. **Wykształcenie jest z 2021 roku** (spis powszechny), reszta z 2024. Zakładamy, że wykształcenie zmienia się wolno.
