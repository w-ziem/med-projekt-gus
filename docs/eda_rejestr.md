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

## Zbiór po zbudowaniu (2026-12-14)
- Gotowy plik: `data/processed/powiaty_2024.csv`, 380 powiatów x 36 kolumn.
- Wynagrodzenie 2024: od 6138 zł (krotoszyński) do 13 673 zł (lubiński), mediana 7419 zł.
- Najwyżej nie jest Warszawa (10 715 zł, 3. miejsce), tylko powiaty górnicze: lubiński (miedź, KGHM) i Jastrzębie-Zdrój (węgiel, JSW). Jeden duży, dobrze płacący pracodawca może dominować nad całym powiatem.
- Najniżej są krotoszyński i kępiński (Wielkopolska), czyli nie wschód Polski. To ciekawy kontrprzykład do hipotezy "wschód = biedniej".
- Braki danych:
  - kapitał zagraniczny: 142 z 380 (37%, tajemnica statystyczna),
  - produkcja sprzedana: 29,
  - dochody budżetu powiatu: 66, czyli wszystkie miasta na prawach powiatu (nie mają osobnego budżetu powiatu).
  - Reszta cech jest pełna.
- % pracujących w przemyśle był ukryty w 9 powiatach. Odtworzyliśmy go dokładnie jako 100% minus pozostałe sektory.
- Odrzucona cecha: firmy 250+ na 1000 mieszk. GUS zaokrągla ją do 0,1, więc prawie wszędzie wychodzi 0 albo 0,1. Zamiast niej bierzemy firmy 50+ na 10 tys. mieszk.
- Studenci: 235 powiatów ma 0, bo nie ma w nich uczelni.

## Kontrola kolumn (2026-12-14)
- Kody GUS sprawdzone dla wszystkich kolumn. Kodu 97 (wartość łączna powiatu i miasta) nie ma nigdzie.
- Kapitał zagraniczny: 142 braki (tajemnica), 19 prawdziwych zer (brak spółek z kapitałem zagranicznym), reszta to poprawne wartości z adnotacją GUS "zmiany metodologiczne".
  - 19 powiatów bez kapitału zagranicznego to głównie wschód i północny wschód. 11 z nich ma płace poniżej mediany kraju, żaden nie przekracza 7900 zł.
- Środki z UE na mieszkańca: mediana 18 zł jest realna, a nie błędem. Zmienna obejmuje tylko środki UE w budżetach gmin i powiatu.
  - Wartości skaczą z roku na rok (powiat bocheński: od 2 do 80 zł w latach 2010-2025), bo środki wpływają przy rozliczaniu projektów. To słaba, zaszumiona cecha.
  - Najwięcej dostają powiaty wschodnie z płacami poniżej mediany. Ewentualna ujemna korelacja z płacą wynikałaby raczej z tego, że środki idą do biedniejszych.

## Wypełnienie danych (2026-12-14, notebook sekcja 1)
- Braki tylko w 3 kolumnach z 36, łącznie 1,7% komórek. Komplet danych ma 174 z 380 powiatów.
- Braki kapitału zagranicznego (142) nie są losowe. Powiaty bez danych są mniejsze, mają mniej firm, więcej rolnictwa, wyższe bezrobocie i niższe płace (Mann-Whitney, p < 0,001). Udział przemysłu bez różnicy (p = 0,76).
  - Najwięcej braków we wschodnich województwach: świętokrzyskie 57%, lubelskie 54%. Najmniej: łódzkie 25%, wielkopolskie 26%.
- Produkcji sprzedanej (29 braków) brakuje częściej tam, gdzie płace są najwyższe: 8 z 38 powiatów w górnych 10%, 21 z 342 wśród pozostałych.
  - wśród reszty przeważają małe, rolnicze powiaty (wyjątki: piaseczyński, grodziski, Żory),
  - na górze są powiaty kojarzone z jednym zakładem (wiedza spoza zbioru): lubiński (KGHM), Jastrzębie-Zdrój (JSW), Płock, łęczyński (Bogdanka), bełchatowski i kozienicki (elektrownie). GUS ukrywa dane, żeby nie ujawnić wyników jednej firmy.
- 17 powiatów nie ma ani kapitału, ani produkcji. 12 nie ma tylko produkcji.
- Usunięcie wierszy z brakami odpada: stracilibyśmy 154 powiaty (41%), w tym 6 z 10 najlepiej i 2 z 10 najsłabiej płacących.
- Propozycja do modelu (do potwierdzenia):
  - kapitał i produkcja: mediana + flaga braku, liczone wewnątrz walidacji krzyżowej,
  - dochody budżetu powiatu: usunąć, bo dla miast cecha „nie dotyczy”,
  - studenci: flaga „jest uczelnia”.

## Zakresy i zmienność (2026-12-14, notebook sekcja 2)
- Płace różnią się między powiatami mało: CV = 0,11, rozpiętość 6138-13 673 zł. Rozkład jest prawostronnie skośny (skośność 2,9, kurtoza 14).
  - Logarytm zmniejsza skośność tylko do 2,0. Bez 2 najwyższych powiatów skośność spada do 1,8.
  - Powyżej górnej granicy IQR (8834 zł) jest 25 powiatów, w tym 13 miast na prawach powiatu. Większość pasuje do trzech grup (poza nimi m.in. poddębicki, wołowski, sochaczewski): duże miasta, powiaty z jednym dużym zakładem (górnictwo, energetyka, rafineria), przedmieścia Warszawy i Wrocławia (pruszkowski, warszawski zachodni, grodziski, wrocławski).
  - To prawdziwe wartości, nie błędy. Nie usuwamy ich.
- Miasta na prawach powiatu: mediana płac 8202 zł wobec 7345 zł w powiatach ziemskich (+857 zł), ale zakresy się nakładają. Najwyższa płaca w kraju (lubiński) jest w powiecie ziemskim.
- Cechy gospodarcze mają rozpiętość do 200× (gęstość), 150× (inwestycje), 130× (produkcja) i dużą skośność. Cechy demograficzne są prawie stałe (CV: % w wieku produkcyjnym 0,02, mediana wieku 0,04).
- Reguła logarytmowania log(1 + x): brak wartości ujemnych, skośność > 1 i logarytm zmniejsza |skośność| co najmniej o połowę. Bez udziałów procentowych, studentów (flaga) i dochodów powiatu (usuwamy). Wychodzi 12 cech: bezrobotni na ofertę, podmioty, firmy 50+, kapitał zagraniczny, inwestycje, produkcja, gęstość, UE, mieszkania oddane, lekarze, noclegi, emisja.
- `pct_miasto` = 100% w każdym z 66 miast na prawach powiatu i w żadnym powiecie ziemskim. Częściowo powtarza flagę `miasto_npp`.
- Miasta na prawach powiatu różnią się prawie we wszystkim: mediana gęstości ok. 19× wyższa, lekarzy 3×, rolnictwo 1,1% wobec 11,6% pracujących. Po logarytmie gęstość ma dwa garby, a drugi tworzą miasta.

## Zależności (2026-12-14, notebook sekcja 3)
- Liczone na cechach po przekształceniach (12 logarytmów, flaga uczelni, bez dochodów powiatu). Korelacje Pearsona i Spearmana dla wszystkich powiatów i osobno dla ziemskich.
- Najsilniej z płacą (Spearman): udział rolnictwa -0,57, log kapitału zagranicznego 0,56, % z wyższym 0,53, udział usług rynkowych 0,53, log inwestycji 0,51, log lekarzy 0,51.
- Kapitał zagraniczny ma dane dla 238 powiatów. Na tych samych 238 jest dopiero 7. (rolnictwo -0,70, usługi rynkowe 0,67, wyższe 0,66, kapitał 0,56). Dlatego nie piszemy, że jest najważniejszy.
- Bez miast na prawach powiatu większość korelacji słabnie (22 z 27), w tym wszystkie najsilniejsze. Spośród najsilniejszych cech najmniej tracą: kapitał (0,47), inwestycje (0,41), produkcja (0,38). Saldo migracji rośnie z 0,13 do 0,25, bo najwyższe saldo mają przedmieścia (wrocławski, grodziski, legionowski, gdański...).
- Logarytm płacy zmienia korelacje o ≤ 0,03.
- **Udział przemysłu**: udział pracujących w przemyśle nie wiąże się z płacą (Spearman 0,00; wśród ziemskich 0,11). Kępiński ma najwyższy udział przemysłu w Polsce (47%) i drugą najniższą płacę. Produkcja sprzedana na mieszkańca działa lepiej (0,38 wśród ziemskich), ale też ma wyjątki (kępiński, wieruszowski).
- **Geografia**: różnice między województwami istotne (Kruskal-Wallis, powiaty ziemskie, p = 2·10⁻¹¹). Wschód jako całość zarabia mniej (mediana 7189 zł wobec 7403 zł, p = 1,8·10⁻⁵), ale podział nie jest prosty. Najniżej: lubelskie, warmińsko-mazurskie, podkarpackie, potem małopolskie, kujawsko-pomorskie, wielkopolskie, łódzkie. Podlaskie i świętokrzyskie powyżej mediany ziemskich. Najwyżej: dolnośląskie, lubuskie, śląskie, opolskie.
  - Wielkopolskie: najniższe bezrobocie (mediana 3,6%), wysoki udział przemysłu (28%), a płace wśród najniższych. Kontrprzykład dla hipotezy rynku pracy.
- **Współliniowość**: pary |Spearman| ≥ 0,7: mediana wieku i przyrost (-0,88), rolnictwo i usługi rynkowe (-0,81), lekarze i wyższe (0,78), rolnictwo i gęstość (-0,75), usługi rynkowe i podmioty (0,75), firmy 50+ i % w miastach (0,75), bezrobocie i bezrobotni na ofertę (0,70).
  - VIF > 10: gęstość 12,5, rolnictwo 12,1, usługi rynkowe 11,6 (przy usuniętym OQ). Po usunięciu gęstości, % w miastach i przyrostu max VIF = 11,1, bo udziały sektorów nadal się wiążą.
  - Decyzja do etapu 2: nie usuwamy cech ręcznie, porównamy Ridge (rozkłada wagę) i Lasso (wybiera z grupy).

## Hipoteza badawcza (zmieniona 2026-12-19, notebook sekcja 4)
- **Hipoteza:** Przeciętne wynagrodzenie jest wyższe tam, gdzie mniej osób pracuje w rolnictwie, a więcej w usługach rynkowych. Rośnie też wraz z udziałem osób z wyższym wykształceniem oraz z inwestycjami i kapitałem zagranicznym na mieszkańca. Sam udział pracujących w przemyśle nie ma większego znaczenia.
- Wcześniejsza wersja mówiła, że płaca zależy „przede wszystkim” od kapitału i produkcji. Dane tego nie pokazują: produkcja jest 11. na liście korelacji (0,43), a kapitał 7. na wspólnych 238 powiatach.
- Kryteria na etap 2: (1) znaki współczynników, (2) znaki bez zmian po dodaniu `miasto_npp` i województwa, a Lasso nie zeruje tych cech, (3) współczynnik przy udziale przemysłu mniejszy co do modułu niż przy każdej z pięciu cech.
- Ocena przypuszczeń, ustalenia dla modelu i ograniczenia: notebook, sekcje 4.1, 4.3 i 4.4.

## Do sprawdzenia w EDA
- Ile braków ma każda cecha w 2024 i w których powiatach.
- ~~Czy miasta na prawach powiatu są outlierami~~ i ~~czy logarytm targetu pomaga~~: sprawdzone w sekcji 2.
- ~~Czy `pct_miasto` i `gestosc` dublują `miasto_npp`~~: tak, częściowo (sekcja 3.5).
- ~~Sekcja 4: wnioski i hipoteza badawcza~~: gotowe.
