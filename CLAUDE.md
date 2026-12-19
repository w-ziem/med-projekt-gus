# Projekt MED: od czego zależy przeciętne wynagrodzenie w powiecie

Projekt zaliczeniowy z przedmiotu Metody Eksploracji Danych (PW, sem. 5).

## Pytanie badawcze

Od czego zależy przeciętne miesięczne wynagrodzenie brutto w powiecie? Budujemy własny zbiór danych z GUS (jeden wiersz = jeden powiat, kolumny = cechy), robimy analizę eksploracyjną, a potem model regresji przewidujący wynagrodzenie z tych cech.

## Etapy i punktacja (z opisu projektu)

1. **Analiza eksploracyjna** (etap bieżący): analiza eksploracyjna zbioru lub jego wycinka i postawienie tezy / zadania badawczego pod model regresji.
   - zależności między danymi (5 pkt)
   - zakresy i stopień zmienności (5 pkt)
   - stopień wypełnienia danych (5 pkt)
   - wizualizacja (5 pkt)
   - Wynik: raport zakończony hipotezą badawczą o relacji między zmiennymi objaśniającymi a zmienną objaśnianą.
2. **Model regresji** (5 pkt) z użyciem metod z wykładu i laboratoriów:
   - dobór cech (5 pkt)
   - regularyzacja (5 pkt)
   - raport z opisem prac i wnioskami z otrzymanych zależności (5 pkt)
3. **Prezentacja** prac i wyników (6 pkt).

Robimy jeden etap naraz. Nie wychodzimy poza to, co jest w opisie etapu.

## Dane

- Źródło: Bank Danych Lokalnych GUS (BDL), API `https://bdl.stat.gov.pl/api/v1`. Dokumentacja: https://api.stat.gov.pl/Home/BdlApi
- Poziom: powiaty, `unit-level=5` (380 jednostek: 314 powiatów ziemskich + 66 miast na prawach powiatu).
- Zmienna objaśniana: przeciętne miesięczne wynagrodzenie brutto (BDL, temat Wynagrodzenia). Uwaga: GUS liczy ją bez podmiotów do 9 pracujących.
- Wybór zmiennych i uzasadnienie: `docs/dane.md`.
- Surowe odpowiedzi API cache'ujemy w `data/raw/`, gotowy zbiór zapisujemy w `data/processed/`.

### Zasady pracy z API BDL

- Każde zapytanie idzie przez `src/bdl_api.py`. Moduł robi cache na dysku, throttling i ma limit zapytań na uruchomienie. Nigdy nie pytamy API z pominięciem cache.
- Klucz API jest w `.env` (`BDL_API_KEY`).
- Pobieramy oszczędnie: najpierw metadane, potem filtrujemy lokalnie, a dopiero na końcu dociągamy konkretne dane.
- Pułapki (WAF, `levels`, curl zamiast urllib) opisuje `notes/bdl_api.md`. Przeczytaj go przed pisaniem nowych zapytań.

## Układ dokumentacji

- `INDEX.md`: spis treści repo, jedna linijka na plik. Aktualizuj go przy każdym nowym albo przeniesionym pliku.
- `docs/`: dla ludzi. Krótko i prosto, tylko to, co potrzebne do zrozumienia i podjęcia decyzji. Bez szczegółów technicznych.
- `notes/`: notatki robocze Claude'a, czyli trwały cache wiedzy (id zmiennych, pułapki API, zakresy lat). Ustalenia zapisujemy tutaj, a nie tylko w czacie.

## Stack

Python 3.13: pandas, numpy, matplotlib, seaborn, scikit-learn, Jupyter. Nowe biblioteki tylko wtedy, gdy rozwiązują realny problem.

## Raporty

- Po polsku, pisane jako autorzy projektu, nigdy jako Claude.
- Każde zdanie w raporcie musimy umieć obronić ustnie.

### Sprawdzanie przed oddaniem

- Do sprawdzania służy skill `sprawdz-raport` (`.claude/skills/sprawdz-raport/`): logika, styl, redakcja, ponowny styl i audyt, czy każdy wniosek wynika z pokazanych danych.
- Autorzy mogą o nim nie wiedzieć. Claude sam go proponuje, gdy kończy się praca nad raportem, notebookiem lub prezentacją albo gdy ktoś pisze, że coś oddajemy. Jednym zdaniem mówi, co skill robi, i uruchamia go po zgodzie, bo używa kilku subagentów.
- Bez tego sprawdzenia Claude nie pisze, że praca jest gotowa do oddania.

## Git
- Claude commituje sam po każdym sensownym postępie, który użytkownik zatwierdził (np. gotowy skrypt pobierający dane, gotowy zbiór, rozdział raportu). Bez zatwierdzenia nie commituje. Push tylko na wyraźną prośbę.
- Wiadomość commita: tryb rozkazujący, po angielsku, max 50 znaków, bez kropki. Bez `Co-Authored-By` i bez żadnej atrybucji AI.
- Nie commitujemy sekretów ani `.env`.
