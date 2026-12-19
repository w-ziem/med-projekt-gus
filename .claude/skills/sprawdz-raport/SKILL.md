---
name: sprawdz-raport
description: Sprawdza raport, sprawozdanie, notebook albo dokumentację przed oddaniem, w pięciu krokach - logika, styl, redakcja, ponowny styl, audyt pochodzenia wniosków (czy każde zdanie wynika z pokazanych danych albo jest oznaczone jako opinia). Działa dla dowolnego przedmiotu, także dla sprawozdań z laboratoriów i tekstów bez danych. Użyj, gdy ktoś mówi "oddajemy", "sprawdź raport", "czy to jest gotowe", "przejrzyj sprawozdanie", "czy to brzmi jak AI", albo gdy kończy się praca nad czymkolwiek, co trafi do prowadzącego.
---

# Sprawdzanie raportu przed oddaniem

Tekst może mieć dobre liczby i czytać się dobrze, a mimo to zawierać wnioski znikąd. Dlatego sprawdzamy osobno logikę, styl i pochodzenie każdego zdania.

Gotowe prompty dla subagentów są w [prompty.md](prompty.md).

## Krok 0. Ustal, co sprawdzasz

Pytaj tylko o to, czego nie da się znaleźć w plikach:

- **Które dokładnie pliki idą do prowadzącego?** Oceniasz wyłącznie je, razem, jako samodzielną całość.
- **Jakie są wymagania i punktacja?**
- **Na jakim etapie jest projekt?** Czego autorzy nie mogą jeszcze wiedzieć?
- **Co jest źródłem faktów?**

| Rodzaj pracy | Skąd może pochodzić fakt w tekście |
|---|---|
| analiza danych, notebook | widoczny wynik komórki, tabela, wykres |
| sprawozdanie z laboratorium | pomiar, obliczenie z pokazanym wzorem, niepewność, instrukcja |
| projekt programistyczny | kod, test, log, pomiar czasu |
| praca opisowa | cytowane źródło |

Każdy inny fakt musi być oznaczony jako założenie, przypuszczenie albo wiedza spoza pracy.

## Krok 1. Logika i styl (dwa subagenty równolegle)

- Użyj promptów „Logika” i „Styl”.
- Gdy skończą, przelicz sam najważniejsze zarzuty. Subagent też się myli.
- Pokaż użytkownikowi krótki raport: cytat, co jest nie tak, poprawka. Nanoś poprawki po jego zgodzie.

## Krok 2. Poprawki i redakcja

- Najpierw błędy rzeczowe, potem styl.
- Do redakcji użyj skilla `humanizer`, jeśli jest dostępny. Nie ma on reguł dla polskiego, więc stosuj zasady z sekcji „Redakcja po polsku”.
- Po redakcji porównaj skryptem liczby w każdym akapicie przed i po. Każda różnica musi być celowa.
- Jeśli praca zawiera kod, uruchom ją od zera na kopii oddawanych plików.

## Krok 3. Ponownie styl i logika

Redakcja psuje zdania: gubi podmiot, rozcina przyczynę od skutku, robi się zbyt potoczna. Puść oba subagenty jeszcze raz, żeby sprawdziły zmienione zdania.

## Krok 4. Audyt pochodzenia (świeży subagent)

Najważniejszy krok i zwykle pomijany. Użyj promptu „Audyt pochodzenia”.

- Zawsze **nowy** subagent, nigdy wznowiony. Poprzednie znają historię poprawek.
- Nie mów mu, jakich błędów się spodziewasz. Jeśli sam znajdzie ten, o którym wiesz, audyt działa.
- Poprawka to jedna z trzech rzeczy: pokazać wynik, oznaczyć zdanie jako przypuszczenie albo je usunąć.

Co wychodzi najczęściej:

- **Patrzenie w przyszłość:** „współczynnik może wyjść słabszy”, choć modelu jeszcze nie ma.
- **Wniosek przed wynikiem:** sekcja 1 tłumaczy coś, co liczy dopiero sekcja 3.
- **Prawdziwy fakt bez źródła:** liczba się zgadza, ale praca nigdzie jej nie pokazuje. To ślad sprawdzeń, których czytelnik nie widzi.
- **Przyczyna z korelacji** i mechanizm podany jak fakt.
- **Dane spoza badanego zakresu:** inny rok, inna próbka, wiedza ogólna.
- **Decyzja bez powodu:** dlaczego te cechy, te progi, ten podział.
- **Kryterium stosowane wybiórczo:** powód odrzucenia jednej cechy pasuje też do innej, która została.

Poprawki po audycie też bywają źródłem błędów, zwłaszcza dopisane uzasadnienia. Nowe zdania sprawdź na danych. Jeśli audyt miał uwagi WAŻNE, powtórz go na nowym subagencie, najwyżej dwa razy. Każda runda coś znajdzie, więc potem popraw resztę, sprawdź zmienione zdania na danych i powiedz użytkownikowi, że nowej wersji nikt już nie audytował.

## Krok 5. Domknięcie

- Przenieś poprawki do pozostałych plików (README, prezentacja, notatki), żeby nie zostały w nich stare tezy.
- Sprawdź paczkę: otwiera się sama, nie odsyła do plików, których w niej nie ma, ma autorów.
- Wypisz decyzje i opinie, które dopisałeś w imieniu autorów. Muszą je potwierdzić, bo będą ich bronić ustnie.
- Powiedz wprost, czego nie sprawdzono.

## Zasady

- Subagenty tylko czytają. Pliki tymczasowe idą poza repo, kod uruchamiają na kopii.
- **Wynik z kontroli nie może trafić do tekstu.** Jeśli przy sprawdzaniu policzysz coś, czego praca nie pokazuje, dodaj to do pracy albo o tym nie pisz. Nie licz wyników następnego etapu.
- Nie edytuj plików, które subagent właśnie czyta.
- Nie szukaj próbek stylu w innych folderach bez pytania. Starsze prace też mogą być wygenerowane.
- Nie dodawaj udawanych błędów ani sztucznej niedbałości. Celem jest tekst, który autorzy rozumieją i umieją obronić.
- Nie zmyślaj opinii ani doświadczeń autorów. Zaproponuj je i poproś o potwierdzenie.
- Werdykt „można oddać” z kroków 1-3 nie zastępuje kroku 4.

## Redakcja po polsku

- Akapity zamiast list z pogrubioną etykietą na początku każdego punktu.
- Bez zapowiedzi typu „widać trzy rzeczy”, chwytliwych tytułów i schematu „nie X, lecz Y”.
- Bez notatek roboczych i odsyłaczy do plików, których czytelnik nie ma.
- Ton autora, który sprawdza: „podejrzewamy”, „nie wiemy”, „zgadza się częściowo”. Nie „potwierdzona” po samej korelacji.
- Nie tnij każdego „bo” i „ale”. Jeśli po rozcięciu znika „dlaczego”, zostaw jedno zdanie.
- Skróty i nazwy kolumn wyjaśnione przy pierwszym użyciu, na wykresach zwykłe nazwy i jednostki.
