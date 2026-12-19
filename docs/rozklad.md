# Rozkład prac i plan rozmowy z prowadzącym

Stan na 2026-12-19: etap 1 (analiza eksploracyjna) gotowy, do oddania folder `etap1_WZ_DB_LL/` (notebook i dwa pliki CSV). Pytania i odpowiedzi na obronę są w [obrona.md](obrona.md).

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
- Zależności: korelacje Pearsona i Spearmana, udział przemysłu, województwa, współliniowość i VIF (sekcja 3).
- Hipoteza badawcza i kryteria jej sprawdzenia w modelu (sekcja 4).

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
- **Bez cech „skutkowych”**, takich jak dochody z PIT czy ceny mieszkań. Naszym zdaniem raczej wynikają z płac, niż je wyjaśniają.

**Problemy, które rozwiązaliśmy:**
- API blokowało zapytania z Pythona. Przeszliśmy na `curl`, dodaliśmy cache i limit zapytań.
- GUS w miejscu braku danych zwraca liczbę 0. Odróżniliśmy prawdziwe zera od braków po kodach atrybutów.
- % pracujących w przemyśle był ukryty w 9 powiatach. Odtworzyliśmy go dokładnie, bo udziały sektorów sumują się do 100%.

**Braki danych.** Są tylko w 3 kolumnach, ale **nie są losowe**:
- Kapitału zagranicznego brakuje w 37% powiatów, głównie małych i biedniejszych (test Manna-Whitneya, p < 0,001).
- Produkcji brakuje częściej tam, gdzie płace są najwyższe (8 z 38 powiatów w górnych 10%). Kojarzymy je z jednym dużym zakładem: KGHM w Lubinie, JSW w Jastrzębiu, rafineria w Płocku.
- Wniosek: nie usuwamy wierszy, bo stracilibyśmy 41% powiatów. Uzupełniamy medianą i dodajemy flagę braku.

Wykres do pokazania: `reports/figures/1_braki_a_placa.png`.

### 2. Zmienność i zależności (Damian, ok. 5 min)

**Zmienność:**
- Płace różnią się mało (współczynnik zmienności 0,11), ale mają długi prawy ogon. Tworzą go głównie duże miasta, powiaty z jednym zakładem i okolice Warszawy i Wrocławia. Mają w BDL kod zwykłej wartości, więc ich nie usuwamy.
- Cechy gospodarcze mają rozpiętość do 200×. Logarytmujemy 12 cech według jednej, jawnej reguły, a nie „na oko”.

**Zależności:**
- Najsilniej z płacą wiążą się: mało rolnictwa (-0,57), kapitał zagraniczny (0,56), wykształcenie (0,53), usługi rynkowe (0,53) i inwestycje (0,51).
- Liczyliśmy korelacje też bez miast na prawach powiatu, żeby oddzielić efekt cechy od efektu „to jest miasto”. Większość korelacji słabnie, najmniej kapitał, inwestycje i produkcja.

**Co nas zaskoczyło:**
1. **Udział przemysłu.** Udział pracujących w przemyśle nie wiąże się z płacą (r = 0,00). Powiat kępiński ma najwięcej przemysłu w Polsce i drugą najniższą płacę. Produkcja sprzedana wiąże się z płacą wyraźniej (0,38 wśród ziemskich).
2. **Wschód zarabia mniej, ale podział nie jest prosty.** Mediana to 7189 zł wobec 7403 zł. Wielkopolskie i łódzkie płacą tak nisko jak wschód, a podlaskie i świętokrzyskie wyżej.
3. **Wielkopolska** ma najniższe bezrobocie w kraju i jedne z najniższych płac. Nie pasuje to do założenia „gdzie brakuje pracy, tam niższe płace”.

**Współliniowość.** Cechy „miejskie” i udziały sektorów dublują informację (VIF > 10). Nie usuwamy ich ręcznie. Dlatego w etapie 2 sprawdzimy regularyzację.

Wykresy do pokazania: `3_korelacje_z_placa.png`, `3_paradoks_przemyslu.png`, `3_place_wojewodztwa.png`.

### 3. Hipoteza i dalsze kroki (Łukasz, ok. 2 min)

**Ocena hipotez wstępnych:**
- Zgadzają się z danymi: rolnictwo, miasta, wykształcenie. Częściowo: wschód, bezrobocie, liczba firm.
- Nie zgadzają się: udział przemysłu (brak związku) i wiek (znak odwrotny).

**Hipoteza badawcza:**
> Przeciętne wynagrodzenie jest wyższe tam, gdzie mniej osób pracuje w rolnictwie, a więcej w usługach rynkowych. Rośnie też wraz z udziałem osób z wyższym wykształceniem oraz z inwestycjami i kapitałem zagranicznym na mieszkańca. Sam udział pracujących w przemyśle nie ma większego znaczenia.

**Etap 2 (model regresji).** Hipotezę uznamy za potwierdzoną, jeśli:
1. Usługi rynkowe, wykształcenie, inwestycje i kapitał dostaną współczynniki dodatnie, a rolnictwo ujemny.
2. Znaki nie zmienią się po dodaniu flagi miasta i województwa, a Lasso nie wyzeruje tych cech.
3. Współczynnik przy udziale przemysłu będzie mniejszy co do modułu niż przy każdej z tych pięciu cech.

Porównamy Ridge i Lasso, a obróbkę braków zrobimy wewnątrz walidacji krzyżowej, żeby dane testowe nie przeciekły do treningu.

## Pytania, które mogą paść

- **Czemu nie usunęliście braków?** Stracilibyśmy 41% powiatów, w tym 6 z 10 najlepiej płacących.
- **Czemu Spearman, a nie tylko Pearson?** Rozkłady są skośne i mają wartości odstające. Spearman jest na nie odporny.
- **Czemu nie usuwacie skorelowanych cech?** Bo regularyzacja (Ridge, Lasso) jest narzędziem dokładnie na ten problem. Ręczny dobór zostawiamy jako punkt odniesienia.
- **Czy kapitał zagraniczny powoduje wyższe płace?** Tego nie wiemy. Mamy jeden rok przekroju, więc pokazujemy współwystępowanie, a nie przyczynę.
- **Czemu w ogonie płac są przedmieścia?** Zakładamy, że płace są przypisane do miejsca pracy, więc mogą tu być widoczne firmy z obrzeży miast. To założenie, nie wynik.
