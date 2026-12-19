# Prompty dla subagentów

Uzupełnij pola w `{...}`. Do każdego promptu doklej część wspólną. Nie dopisuj, jakich błędów się spodziewasz.

## Część wspólna

> Odpowiadaj po polsku. Praca: {przedmiot, temat, poziom studiów, liczba autorów}.
> Oddawane są WYŁĄCZNIE te pliki: {lista ścieżek}. Oceniaj je jako samodzielną całość, tak jak zobaczy je prowadzący.
> Etap: {co jest zrobione}. Autorzy nie mogą jeszcze znać: {wyniki późniejszych etapów albo „nie dotyczy”}.
>
> Zasady: tylko odczyt. Niczego nie zmieniaj w repo ani w oddawanych plikach, nie commituj, nie uruchamiaj kolejnych agentów. Nie wysyłaj tekstu do zewnętrznych usług. Pliki tymczasowe tylko w {katalog tymczasowy}. Kod uruchamiaj na kopii. Nie licz wyników następnego etapu.
>
> Wynik: zwięzły raport punktowy od najważniejszych. Każda uwaga: waga, miejsce (w notebooku indeks komórki od 0 i sekcja), DOSŁOWNY cytat, co jest nie tak, gotowa poprawka. Powtarzający się problem opisz raz, z 2-3 cytatami i liczbą wystąpień. Wagi: KRYTYCZNE = praca się nie otwiera, nie działa albo główny wniosek jest błędny; WAŻNE = prowadzący może to podważyć; DROBNE = reszta. Na końcu: co jest dobre i czego nie ruszać, czego nie udało się sprawdzić, jedno zdanie werdyktu. Nie wymyślaj problemów na siłę.

Wskazówka techniczna: notebook z wykresami jest duży. Wypisz komórki skryptem bez obrazków, a wykresy zapisz do PNG i obejrzyj osobno.

## Logika

> Sprawdź poprawność merytoryczną. Wymagania i punktacja: {wklej}.
> 1. Wymagania: dla każdego kryterium, czy jest spełnione, gdzie i czego brakuje.
> 2. Liczby: przelicz samodzielnie ze źródła KAŻDĄ liczbę i każde twierdzenie z tekstu, także rankingi, nazwy, „najwyższy” i „najniższy”. Porównaj z tabelami i wykresami. {Laboratorium: jednostki, wzory, niepewności, cyfry znaczące, porównanie z wartością teoretyczną.}
> 3. Metody: czy są dobrane i opisane poprawnie, czy ich założenia są spełnione.
> 4. Wnioski: czy wynikają z danych, czy sekcje sobie nie przeczą, czy teza da się sprawdzić i czy jest jasne, kiedy uznamy ją za potwierdzoną.
> 5. Dane: duplikaty, jednostki, zera a braki, wartości niemożliwe. Czy porównywane wartości policzono na tej samej próbie?
> 6. Odtwarzalność: skopiuj dokładnie oddawane pliki do pustego katalogu i uruchom od zera. Czy działa, czy wyniki są te same, czy tekst nie odsyła do plików, których tam nie ma?

## Styl

> Oceń styl i czytelność. Prowadzący {nastawienie do AI, oczekiwany ton}. Tekst ma się czytać płynnie, na poziomie autorów, którzy rozumieją każde zdanie i umieją je obronić ustnie.
> 1. Płynność: ciąg myśli czy posiekane listy, przejścia między sekcjami, komentarz po każdym wykresie i tabeli, zdania za gęste od liczb.
> 2. Maszynowe wzorce: pogrubiona etykieta przed każdym punktem, zapowiadanie wyliczeń, chwytliwe tytuły, „nie X, lecz Y”, powtarzalny rytm zdań, zbyt gładkie podsumowania, kalki z angielskiego, notatki robocze. Policz wystąpienia.
> 3. Ton: miejsca zbyt pewne siebie i miejsca, gdzie brakuje własnego zdania lub powodu decyzji.
> 4. Poziom: pojęcia bez wyjaśnienia albo ponad poziom kursu.
> 5. Język: literówki, interpunkcja, odmiana, niekonsekwentne nazwy i jednostki.
> 6. Wygląd: obejrzyj wszystkie wykresy i tabele. Osie, jednostki, nachodzące etykiety, surowe nazwy zmiennych, strona tytułowa, autorzy.
>
> Nie proponuj sztucznych błędów.

## Ponowny styl i logika po redakcji

> Tekst został zmieniony po poprzedniej rundzie. Czytaj obecną wersję od nowa, nie z pamięci.
> 1. Czy poprzednie uwagi są naprawione? Przy nienaprawionych podaj cytat.
> 2. Czy redakcja zmieniła sens zdania albo wprowadziła nieprawdę? Przelicz zdania zmienione.
> 3. Czy redakcja przesadziła: zgubiony podmiot, rozcięta przyczyna i skutek, zdania zbyt potoczne, nowe powtarzane zwroty?
> 4. Czy sekcje nadal są ze sobą zgodne?

## Audyt pochodzenia

> Zrób audyt pochodzenia każdego wniosku. Pytanie główne: czy każde twierdzenie, wyjaśnienie i hipoteza (a) wynika z tego, co jest POKAZANE w tej pracy, albo (b) jest wyraźnie oznaczone jako opinia, przypuszczenie, założenie lub wiedza spoza pracy? Szukasz zdań, które nie są ani jednym, ani drugim.
>
> Dopuszczalne źródła faktów: {z tabeli w kroku 0}.
>
> Typowe wady:
> 1. Rozumowanie znikąd: zdanie brzmi jak wniosek, a nic go nie pokazuje. Także fakt, którego praca nie pokazuje, choćby był prawdziwy po przeliczeniu.
> 2. Dane spoza badanego zakresu: inny okres, inna próbka, inne źródło, wiedza ogólna podana jak wynik.
> 3. Patrzenie w przyszłość: zdania zdradzające znajomość wyników, których autorzy jeszcze nie mają, zbyt trafne przewidywania bez podstawy, wnioski użyte przed ich uzyskaniem.
> 4. Przyczynowość z korelacji, uogólnienie z jednego przykładu, mechanizm podany jako fakt.
> 5. Decyzja bez powodu albo z powodem, którego praca nie pokazuje.
> 6. Ślady niewidocznych prób: odniesienia do sprawdzeń, których w pracy nie ma.
> 7. Kryterium stosowane wybiórczo: powód odrzucenia jednej rzeczy pasuje też do innej, którą autorzy zostawili. Sprawdź to przy każdej decyzji.
> 8. Sprzeczność między sekcjami: jedna mówi „to za mało, żeby wnioskować”, a inna na tym opiera wniosek.
>
> W porządku są: wiedza z wykładu o własnościach metod, zwykłe plany na kolejny etap, odwołania w przód z podanym numerem sekcji. Opis pracy autorów, którego nie da się sprawdzić w plikach, wypisz osobno jako „do potwierdzenia przez autorów”. Błędne liczby i zaokrąglenia też zgłaszaj. Wolno Ci policzyć opisowo, czy teza ma podstawę w danych, ale nie wolno dopasowywać modelu z następnego etapu.
>
> Metoda: przejdź zdanie po zdaniu przez cały tekst, tabele, podpisy i tytuły wykresów. Dla każdego twierdzenia wskaż miejsce, które je potwierdza, albo słowo oznaczające opinię. Nie przepuszczaj zdań dlatego, że brzmią rozsądnie.
>
> Nie czytaj: {notatki, dokumentacja robocza, pliki właśnie edytowane}. Zaburzyłyby świeże spojrzenie.
>
> Przy każdej uwadze podaj numer wady, czego brakuje w pracy, czy po przeliczeniu to prawda, i poprawkę: pokazać wynik, oznaczyć jako przypuszczenie albo usunąć.
