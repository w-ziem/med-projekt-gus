# Spis treści

Projekt MED: od czego zależy przeciętne wynagrodzenie w powiecie (dane GUS BDL).

## Dla ludzi
- [CLAUDE.md](CLAUDE.md): cel projektu, etapy z punktacją i zasady pracy w repo.
- [docs/dane.md](docs/dane.md): jakie dane bierzemy i dlaczego, podjęte i otwarte decyzje.
- [docs/eda_rejestr.md](docs/eda_rejestr.md): rejestr faktów do raportu EDA (krótkie wpisy na bieżąco).

## Notatki robocze (szczegóły techniczne)
- [notes/bdl_api.md](notes/bdl_api.md): jak działa API BDL, limity, pułapki i jak pobieramy oszczędnie.
- [notes/bdl_zmienne.md](notes/bdl_zmienne.md): shortlista zmiennych z id BDL i zakresem lat.
- [notes/bdl_katalog_powiat.md](notes/bdl_katalog_powiat.md): pełna lista tematów BDL z danymi dla powiatów.

## Kod
- [src/bdl_api.py](src/bdl_api.py): klient API BDL z cache na dysku i limitem zapytań.
- [src/bdl_crawl.py](src/bdl_crawl.py): pobiera drzewo tematów BDL do `data/raw/bdl_subjects.json`.
- [src/bdl_variables.py](src/bdl_variables.py): pobiera listy zmiennych dla shortlisty tematów do `data/raw/bdl_variables.json`.

## Dane
- `data/raw/bdl_cache/`: surowe odpowiedzi API, po jednym pliku JSON na zapytanie.
- `data/raw/bdl_subjects.json`: drzewo tematów (kategoria > grupa > podgrupa) z poziomami danych.
- `data/raw/bdl_variables.json`: zmienne (id, wymiary, jednostki) dla tematów z shortlisty.
