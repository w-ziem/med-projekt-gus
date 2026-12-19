# Spis treści

Projekt MED: od czego zależy przeciętne wynagrodzenie w powiecie (dane GUS BDL).

## Dla ludzi
- [CLAUDE.md](CLAUDE.md): cel projektu, etapy z punktacją i zasady pracy w repo.
- [docs/dane.md](docs/dane.md): jakie dane bierzemy i dlaczego, podjęte i otwarte decyzje.
- [docs/eda_rejestr.md](docs/eda_rejestr.md): rejestr faktów do raportu EDA (krótkie wpisy na bieżąco).
- [docs/obrona.md](docs/obrona.md): pytania i odpowiedzi na obronę etapu 1.
- [docs/rozklad.md](docs/rozklad.md): podział prac na 3 osoby i plan rozmowy z prowadzącym (co robiliśmy, wnioski, dlaczego).
- [docs/cechy.md](docs/cechy.md): rejestr cech: co każda kolumna mówi, jak ją liczymy, jak wejdzie do modelu, plus nietypowe momenty.

## Skille Claude'a
- [.claude/skills/sprawdz-raport/SKILL.md](.claude/skills/sprawdz-raport/SKILL.md): sprawdzanie dowolnego raportu przed oddaniem, krok po kroku. Prompty dla subagentów: [prompty.md](.claude/skills/sprawdz-raport/prompty.md).

## Notatki robocze (szczegóły techniczne)
- [notes/bdl_api.md](notes/bdl_api.md): jak działa API BDL, limity, pułapki i jak pobieramy oszczędnie.
- [notes/bdl_zmienne.md](notes/bdl_zmienne.md): shortlista zmiennych z id BDL i zakresem lat.
- [notes/bdl_katalog_powiat.md](notes/bdl_katalog_powiat.md): pełna lista tematów BDL z danymi dla powiatów.

## Kod
- [src/bdl_api.py](src/bdl_api.py): klient API BDL z cache na dysku i limitem zapytań.
- [src/bdl_crawl.py](src/bdl_crawl.py): pobiera drzewo tematów BDL do `data/raw/bdl_subjects.json`.
- [src/bdl_variables.py](src/bdl_variables.py): pobiera listy zmiennych dla shortlisty tematów do `data/raw/bdl_variables.json`.
- [src/build_dataset.py](src/build_dataset.py): buduje zbiór 2024 (lista cech, przeliczenia, self-checki).
- [src/build_report.py](src/build_report.py): składa raport Markdown do PDF (przez Chrome): `python src/build_report.py reports/raport_eda.md`.
- [requirements.txt](requirements.txt): biblioteki. Środowisko: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.

## Zbiór
- `data/processed/powiaty_2024.csv`: **gotowy zbiór**, 380 powiatów x 36 kolumn. Czytaj z `dtype={"teryt": str, "wojewodztwo": str, "podregion": str}`.
- `data/interim/powiaty_2024_przed_czyszczeniem.csv`: dane sprzed czyszczenia, prosto z BDL: jeden wiersz to jedna wartość jednej cechy w powiecie, z kodem GUS (do kontroli braków).

## Do oddania
- `etap1_WZ_DB_LL/`: paczka na etap 1: notebook i oba pliki CSV w jednym katalogu. Notebook to `notebooks/01_eda.ipynb` pod nazwą `analiza_eksploracyjna_1_WZ_DB_LL.ipynb`, różni się od wersji roboczej tylko ścieżkami do CSV i brakiem zapisu wykresów do plików.

## Analiza
- [notebooks/01_eda.ipynb](notebooks/01_eda.ipynb): analiza eksploracyjna kompletna: 0. kontrola kolumn, 1. wypełnienie, 2. zmienność, 3. zależności, 4. wnioski i hipoteza badawcza.
- [reports/raport_eda.md](reports/raport_eda.md): skrót notebooka w formie raportu (też jako `reports/raport_eda.pdf`). Nie jest oddawany, na etap 1 idzie `etap1_WZ_DB_LL/`.
- `reports/figures/`: wykresy zapisywane przez notebook.

## Dane
- `data/raw/bdl_cache/`: surowe odpowiedzi API, po jednym pliku JSON na zapytanie.
- `data/raw/bdl_subjects.json`: drzewo tematów (kategoria > grupa > podgrupa) z poziomami danych.
- `data/raw/bdl_variables.json`: zmienne (id, wymiary, jednostki) dla tematów z shortlisty.
