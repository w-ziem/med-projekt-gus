# Notatki: praca z API BDL GUS

Ustalenia z rozpoznania API (grudzień 2026). Plik żyje: dopisujemy, gdy coś odkryjemy.

## Limity i blokady

- Limity z dokumentacji ([Opis metod API BDL v1](https://api.stat.gov.pl/Content/files/bdl/Opis_metod_API_BDL_v1.pdf)):
  - anonimowo: 5 / s, 100 / 15 min, 1000 / 12 h, 10 000 / 7 dni
  - z kluczem (nagłówek `X-ClientId`): 10 / s, 500 / 15 min, 5000 / 12 h, 50 000 / 7 dni
- Stan limitu jest w nagłówkach odpowiedzi: `X-Rate-Limit-Remaining`, `X-Rate-Limit-Reset`. Z kluczem `Remaining` startuje od 50 000, bez klucza od 10 000. Tak sprawdzamy, czy klucz działa.
- Przed API stoi WAF (FortiWeb). Po przekroczeniu limitu blokuje IP: HTTP 500 i strona HTML "Strona została zablokowana ze względów bezpieczeństwa".
- WAF w pewnym momencie zaczął odrzucać zapytania z Pythona (`urllib`) z kodem 500, a ten sam URL z `curl` dostawał 200. Nie pomogła zmiana `User-Agent` ani dodanie `Accept`. Dlatego pobieramy przez `curl`.
- Pojedyncze 500 zdarzają się też losowo, więc robimy jeden retry po 20 s.
- Klucz trzymamy w `.env` jako `BDL_API_KEY`, nigdy w kodzie.

## Struktura BDL

- Drzewo tematów: kategoria `K` > grupa `G` > podgrupa `P` > zmienne (id liczbowe).
  - Endpoint: `subjects?parent-id=...`.
  - Zmienne podgrupy: `variables?subject-id=P...`.
- Poziomy jednostek (`unit-level`): 5 = powiat, 6 = gmina. Poziom 7 to gminy z podziałem na miasto i wieś.
- Pole `levels` przy temacie oznacza najniższe poziomy, na których temat ma dane, a nie wszystkie dostępne poziomy.
  - Temat z `levels: [6]` ma dane gminne, które GUS agreguje też do powiatu.
  - Filtr "temat ma dane dla powiatu" to więc `max(levels) >= 5`, a nie `5 in levels`.
- Jednostki powiatowe: `units?level=5` (4 zapytania, 382 jednostki = 380 + 2 historyczne).
  - `kind`: '1' = powiat ziemski (315), '2' = miasto na prawach powiatu (67). Nazwy miast zaczynają się od "Powiat m.".
  - id ma 12 znaków, np. `011212001000`. Znaki [2:4] to kod TERYT województwa (12 = małopolskie). `parentId` to podregion NUTS3.
- Stronicowanie: `page-size` maks. 100, kolejna strona jest w `links.next`.

## Pobieranie oszczędnie

- Klient: `src/bdl_api.py`, funkcje `fetch(url)` i `get(path)`, gdzie `get` pobiera wszystkie strony. Throttling: 2 s z kluczem, 9,5 s bez klucza. Limit to 200 zapytań na jedno uruchomienie.
- Każdą odpowiedź zapisujemy w `data/raw/bdl_cache/` (nazwa pliku = md5 URL-a). Ponowne uruchomienie czyta z dysku i nie pyta API.
- Zakres lat zmiennej da się sprawdzić 1 zapytaniem: `data/by-variable/{id}?unit-level=5&page-size=1`. Zwraca jeden powiat ze wszystkimi latami, a `totalRecords` podaje liczbę jednostek.
- Zużycie na 2026-12-14: ok. 230 zapytań z kluczem, w tym drzewo tematów, zmienne 35 tematów i zakresy lat 32 zmiennych.
- Kolejność:
  1. Drzewo tematów dla wybranych kategorii.
  2. Lokalne filtrowanie.
  3. Zmienne tylko dla wybranych podgrup.
  4. Dane przez `data/by-variable/{id}?unit-level=5`, wszystkie lata w jednym zapytaniu, 4 strony na 380 powiatów.

## Katalogi

- `notes/bdl_katalog_powiat.md`: wszystkie tematy (P) z 17 kategorii, które mają dane dla powiatów (964 tematy).
- `notes/bdl_zmienne.md`: shortlista zmiennych z id i zakresem lat.
