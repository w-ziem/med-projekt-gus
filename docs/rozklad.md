# Rozkład prac i plan rozmowy z prowadzącym

Stan na 2026-12-14: etap 1 (analiza eksploracyjna) gotowy, raport w `reports/raport_eda.pdf`.

## Podział prac

| Osoba | Zakres |
|---|---|
| **Wojtek** | dane: rozpoznanie API GUS, wybór zmiennych, budowa zbioru, kontrola jakości, braki danych |
| **Damian** | analiza: zmienność, zależności, hipoteza badawcza, notebook |
| **Łukasz** | raport: redakcja, złożenie PDF, ocena hipotez wstępnych |

### Wojtek: dane i ich jakość
- Rozpoznanie API Banku Danych Lokalnych GUS: limity, blokada przez WAF, cache odpowiedzi na dysku (`src/bdl_api.py`, `notes/bdl_api.md`).
- Przegląd tematów BDL i wybór ok. 30 zmiennych w 7 grupach, każda grupa z hipotezą (`docs/dane.md`).
- Odrzucenie cech „skutkowych” (PIT, ceny mieszkań, pomoc społeczna) i serii „Rozkład wynagrodzeń” (za krótka).
- Budowa zbioru 2024: 380 powiatów × 36 kolumn, przeliczenia na mieszkańca, testy poprawności (`src/build_dataset.py`).
- Kontrola kodów GUS, czyli rozróżnienie prawdziwych zer i ukrytych braków (notebook, sekcja 0).
- Analiza braków danych i propozycja ich obsługi w modelu (notebook, sekcja 1).

### Damian: analiza
- Notebook `notebooks/01_eda.ipynb`, struktura zgodna z kryteriami oceny.
- Zakresy i zmienność: statystyki, rozkład płac, reguła logarytmowania, miasta a powiaty ziemskie (sekcja 2).
- Zależności: korelacje Pearsona i Spearmana, paradoks przemysłu, województwa, współliniowość i VIF (sekcja 3).
- Hipoteza badawcza i cztery tezy do sprawdzenia w modelu (sekcja 4).

### Łukasz: raport
- Redakcja raportu `reports/raport_eda.md` i złożenie PDF (`src/build_report.py`).
- Tabela oceny hipotez wstępnych: która się potwierdziła, a która nie (raport, sekcja 5).
- Przygotowanie wystąpienia: kolejność, wykresy do pokazania.

## Co opowiemy na zajęciach

Ok. 10 minut, każdy mówi o swojej części. Kolejność jak w raporcie.

### 1. Pytanie i dane (Wojtek, ok. 3 min)

**Co zrobiliśmy.** Pytanie badawcze: od czego zależy przeciętne wynagrodzenie brutto w powiecie. Zbiór zbudowaliśmy sami z API GUS (BDL): 380 powiatów, rok 2024, 28 cech w 7 grupach plus województwo.

**Dlaczego tak:**
- **Rok 2024**, bo to ostatni rok, w którym są wszystkie cechy. Kapitał zagraniczny, inwestycje i produkcja kończą się na 2024.
- **Powiaty**, bo dla gmin GUS nie podaje wynagrodzeń, a województw jest tylko 16.
- **Bez cech „skutkowych”**, takich jak dochody z PIT czy ceny mieszkań. Wynikają z płac, więc przewidywałyby je świetnie, ale nic by nie wyjaśniały.

**Problemy, które rozwiązaliśmy:**
- API blokowało zapytania z Pythona. Przeszliśmy na `curl`, dodaliśmy cache i limit zapytań.
- GUS w miejscu braku danych zwraca liczbę 0. Odróżniliśmy prawdziwe zera od braków po kodach atrybutów.
- % pracujących w przemyśle był ukryty w 9 powiatach. Odtworzyliśmy go dokładnie, bo udziały sektorów sumują się do 100%.

**Braki danych.** Są tylko w 3 kolumnach, ale **nie są losowe**:
- Kapitału zagranicznego brakuje w 37% powiatów, głównie małych i biedniejszych (test Manna-Whitneya, p < 0,001).
- Produkcji brakuje na obu końcach skali płac: w małych powiatach i tam, gdzie dominuje jeden zakład (KGHM w Lubinie, JSW w Jastrzębiu, Płock).
- Wniosek: nie usuwamy wierszy, bo stracilibyśmy 40% powiatów. Uzupełniamy medianą i dodajemy flagę braku.

Wykres do pokazania: `reports/figures/1_braki_a_placa.png`.

### 2. Zmienność i zależności (Damian, ok. 5 min)

**Zmienność:**
- Płace różnią się mało (współczynnik zmienności 0,11), ale mają długi prawy ogon. Tworzą go duże miasta, powiaty z jednym zakładem i przedmieścia. To prawdziwe wartości, więc ich nie usuwamy.
- Cechy gospodarcze mają rozpiętość do 200×. Logarytmujemy 12 cech według jednej, jawnej reguły, a nie „na oko”.

**Zależności:**
- Najsilniej z płacą wiążą się: mało rolnictwa (-0,57), kapitał zagraniczny (0,56), wykształcenie (0,53), usługi rynkowe (0,53) i inwestycje (0,51).
- Liczyliśmy korelacje też bez miast na prawach powiatu, żeby oddzielić efekt cechy od efektu „to jest miasto”. Większość korelacji słabnie, ale cechy gospodarcze zostają silne.

**Trzy zaskoczenia, które zmieniły hipotezę:**
1. **Paradoks przemysłu.** Udział pracujących w przemyśle nie wiąże się z płacą (r = 0,00). Powiat kępiński ma najwięcej przemysłu w Polsce i drugą najniższą płacę. Liczy się wartość produkcji i kapitał, a nie liczba pracujących.
2. **Nie ma prostego podziału na wschód i zachód.** Wielkopolskie i łódzkie płacą tak nisko jak wschód, a podlaskie i świętokrzyskie wyżej.
3. **Wielkopolska** ma najniższe bezrobocie w kraju i jedne z najniższych płac. To przeczy hipotezie „gdzie brakuje pracy, tam niższe płace”.

**Współliniowość.** Cechy „miejskie” i udziały sektorów dublują informację (VIF > 10). Nie usuwamy ich ręcznie. To argument za regularyzacją w etapie 2.

Wykresy do pokazania: `3_korelacje_z_placa.png`, `3_paradoks_przemyslu.png`, `3_place_wojewodztwa.png`.

### 3. Hipoteza i dalsze kroki (Łukasz, ok. 2 min)

**Ocena hipotez wstępnych:**
- Potwierdziły się: kapitał, inwestycje, rolnictwo, urbanizacja, wykształcenie.
- Odrzuciliśmy: udział przemysłu, podział wschód–zachód i wiek. Przy wieku znak jest odwrotny, bo starszą ludność mają duże miasta.

**Hipoteza badawcza:**
> Wynagrodzenie w powiecie zależy przede wszystkim od tego, ile kapitału i jakiej wartości produkcji ma lokalna gospodarka, a nie od tego, ile osób pracuje w przemyśle. Rośnie z kapitałem zagranicznym, inwestycjami, produkcją, usługami rynkowymi i wykształceniem, maleje z udziałem rolnictwa. Zależności utrzymują się po uwzględnieniu miasta i województwa.

**Etap 2 (model regresji):** sprawdzimy cztery konkretne tezy:
1. Współczynniki będą miały oczekiwane znaki, a Lasso zostawi te cechy w modelu.
2. Współczynniki nie znikną po dodaniu flagi miasta i województwa.
3. Udział przemysłu dostanie współczynnik bliski zera.
4. Największe błędy będą w powiatach jednozakładowych.

Porównamy Ridge i Lasso, a obróbkę braków zrobimy wewnątrz walidacji krzyżowej, żeby dane testowe nie przeciekły do treningu.

## Pytania, które mogą paść

- **Czemu nie usunęliście braków?** Bo nie są losowe. Usunięcie wycięłoby najbiedniejsze i najbogatsze powiaty.
- **Czemu Spearman, a nie tylko Pearson?** Rozkłady są skośne i mają wartości odstające. Spearman jest na nie odporny.
- **Czemu nie usuwacie skorelowanych cech?** Bo regularyzacja (Ridge, Lasso) jest narzędziem dokładnie na ten problem. Ręczny dobór zostawiamy jako punkt odniesienia.
- **Czy kapitał zagraniczny powoduje wyższe płace?** Tego nie wiemy. Mamy jeden rok przekroju, więc pokazujemy współwystępowanie, a nie przyczynę.
- **Czemu w ogonie płac są przedmieścia?** GUS liczy płacę według miejsca pracy, a firmy lokują się na obrzeżach aglomeracji.
