# Rejestr faktów do analizy eksploracyjnej

Krótkie wpisy do opisania w raporcie EDA albo do zapamiętania. Dopisujemy na bieżąco, najnowsze na dole sekcji.

## Zbiór danych
- Źródło: Bank Danych Lokalnych GUS, poziom powiatów.
- Przekrój za jeden rok: **2024**. To ostatni rok, w którym są wszystkie kandydackie cechy (kapitał zagraniczny, nakłady inwestycyjne i produkcja sprzedana kończą się na 2024).
- Jednostki: 380 powiatów, w tym 66 miast na prawach powiatu. Lista jednostek BDL ma 382 pozycje, bo zawiera 2 jednostki historyczne ze zmian podziału. Te 2 odfiltrowujemy.
- Zmienna objaśniana: przeciętne miesięczne wynagrodzenie brutto [zł].
- Ograniczenie zmiennej objaśnianej: GUS nie wlicza firm do 9 pracujących. W powiatach z dużym udziałem mikrofirm płaca może być przez to zawyżona albo zaniżona.
- Wykształcenie mamy tylko z NSP 2021. Przyjmujemy, że struktura wykształcenia zmienia się wolno, więc rok 2021 opisuje też 2024.

## Decyzje i odrzucone cechy
- Odrzucamy cechy "skutkowe", czyli takie, które raczej wynikają z wysokości płac, niż ją wyjaśniają:
  - dochody gmin z udziału w PIT na mieszkańca (to wprost podatek od płac),
  - średnia cena 1 m² mieszkania,
  - zasięg pomocy społecznej.
  
  Przewidywałyby płacę dobrze, ale nic by nie mówiły o tym, od czego ona zależy.
- Odrzucamy wynagrodzenia z badania "Rozkład wynagrodzeń". Seria ma tylko lata 2024-2026 i dane miesięczne.
- Miasta na prawach powiatu zostają w zbiorze, bo model ma przewidywać też dla nich. Dostają flagę `miasto_npp` (w BDL `kind = 2`).

## Geografia
- BDL nie ma współrzędnych ani odległości od dużego miasta.
- Z BDL za darmo mamy:
  - województwo (kod TERYT w id jednostki),
  - podregion NUTS3 (jednostka nadrzędna powiatu).
- Hipoteza: wschód Polski zarabia mniej (podział Polska A / Polska B). Sprawdzimy to przez województwo albo przez długość geograficzną.
- Hipoteza: bliskość dużego miasta podnosi płace, bo do miasta się dojeżdża, a firmy lokują się wokół aglomeracji. Do tego potrzebne są współrzędne z innego źródła niż BDL.

## Do sprawdzenia w EDA
- Ile braków ma każda cecha w 2024 i w których powiatach.
- Czy miasta na prawach powiatu są outlierami (Warszawa na pewno).
- Rozkład zmiennej objaśnianej: czy jest skośny i czy logarytm pomaga.
