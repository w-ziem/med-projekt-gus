# Od czego zależy przeciętne wynagrodzenie w powiecie?

**Etap 1: analiza eksploracyjna**
Metody Eksploracji Danych, Politechnika Warszawska
Autorzy: Wojciech Ziembowicz, Damian Brudkowski, Łukasz Leśniak

To skrót notebooka. Na etap 1 oddajemy sam notebook z danymi (`etap1_WZ_DB_LL/`). Obliczenia i wszystkie wykresy: `notebooks/01_eda.ipynb`. Budowa zbioru: `src/build_dataset.py`.

## 1. Cel i dane

Chcemy ustalić, od czego zależy przeciętne miesięczne wynagrodzenie brutto w powiecie, i przygotować grunt pod model regresji, który przewiduje je z cech powiatu.

**Źródło.** Bank Danych Lokalnych GUS, pobrany przez API. Bierzemy przekrój za **2024 rok**, bo to ostatni rok, w którym dostępne są wszystkie cechy.

**Jednostki.** 380 powiatów: 314 ziemskich i 66 miast na prawach powiatu. Jeden wiersz to jeden powiat.

**Zmienna objaśniana.** Przeciętne miesięczne wynagrodzenie brutto [zł]. Nie obejmuje mikrofirm, czyli firm do 9 pracujących, więc nasze wnioski też ich nie dotyczą.

**Cechy.** 28 cech liczbowych w 7 grupach, do tego województwo:

| Grupa | Przykładowe cechy |
|---|---|
| Struktura gospodarki | % pracujących w rolnictwie, przemyśle, budownictwie, usługach; kapitał zagraniczny, inwestycje i produkcja sprzedana na mieszkańca |
| Rynek pracy | stopa bezrobocia, bezrobotni na 1 ofertę pracy |
| Przedsiębiorczość | podmioty w REGON i firmy z 50+ pracownikami na 10 tys. mieszkańców |
| Urbanizacja | % ludności w miastach, gęstość zaludnienia, flaga „miasto na prawach powiatu” |
| Demografia | % w wieku produkcyjnym, mediana wieku, przyrost naturalny, saldo migracji |
| Kapitał ludzki | % osób z wyższym wykształceniem (spis 2021), studenci |
| Inne | lekarze, noclegi, samochody, mieszkania oddane, środki UE, emisja zanieczyszczeń |

Celowo pominęliśmy cechy, które są raczej skutkiem płac niż ich przyczyną: dochody gmin z podatku PIT, ceny mieszkań i zasięg pomocy społecznej. Dobrze przewidywałyby płacę, ale nic by nie mówiły o tym, od czego ona zależy.

**Kontrola jakości.** BDL zwraca przy każdej wartości kod atrybutu. Część kodów oznacza brak danych, choć API podaje wtedy liczbę 0. Sprawdziliśmy kody we wszystkich kolumnach i każdą taką wartość zamieniliśmy na brak. Prawdziwe zera, np. 0 studentów w powiecie bez uczelni, zostawiliśmy.

## 2. Stopień wypełnienia danych

Braki są tylko w 3 kolumnach z 36, łącznie 1,7% komórek. Komplet danych ma jednak tylko 174 z 380 powiatów.

| Cecha | Braki | Przyczyna |
|---|---|---|
| kapitał zagraniczny na mieszkańca | 142 (37%) | tajemnica statystyczna GUS |
| dochody budżetu powiatu na mieszkańca | 66 (17%) | miasta na prawach powiatu nie mają osobnego budżetu powiatu |
| produkcja sprzedana przemysłu na mieszkańca | 29 (8%) | tajemnica statystyczna GUS |

Dodatkowo % pracujących w przemyśle był ukryty w 9 powiatach. Odtworzyliśmy go dokładnie jako 100% minus pozostałe sektory.

**Braki kapitału nie wyglądają na losowe.** Powiaty bez danych o kapitale zagranicznym są mniejsze, mają mniej firm, więcej rolnictwa, wyższe bezrobocie i niższe płace. Wszystkie te różnice są istotne w teście Manna-Whitneya (p < 0,001). Najwięcej braków jest w województwach świętokrzyskim (57%) i lubelskim (54%), najmniej w łódzkim (25%).

Produkcji sprzedanej brakuje częściej w powiatach z najwyższymi płacami: w górnych 10% to 8 powiatów z 38, a wśród pozostałych 21 z 342. Są wśród nich powiaty, które kojarzymy z jednym dużym zakładem: lubiński (KGHM), Jastrzębie-Zdrój (JSW), Płock (rafineria), łęczyński (kopalnia Bogdanka), bełchatowski i kozienicki (elektrownie). O zakładach wiemy spoza zbioru. Wśród pozostałych przeważają małe, rolnicze powiaty.

![Płace w powiatach z ukrytymi danymi i bez](figures/1_braki_a_placa.png)

**Co z tego wynika.** Usunięcie powiatów z brakami odpada, bo stracilibyśmy 154 powiaty (41%), w tym 6 z 10 najlepiej płacących. Dlatego w modelu:
- braki kapitału i produkcji uzupełnimy medianą i dodamy flagę „brak danych”, bo sam brak niesie informację o powiecie,
- dochody budżetu powiatu usuniemy, bo dla miast ta cecha nie istnieje,
- liczbę studentów zamienimy na flagę „w powiecie jest uczelnia”, bo 235 powiatów ma 0.

## 3. Zakresy i stopień zmienności

| Cecha | min | mediana | max | CV | skośność |
|---|---|---|---|---|---|
| **wynagrodzenie [zł]** | 6138 | 7419 | 13 673 | 0,11 | 2,89 |
| stopa bezrobocia [%] | 1,0 | 6,5 | 23,5 | 0,54 | 0,93 |
| % pracujących w rolnictwie | 0,2 | 9,8 | 40,4 | 0,78 | 0,93 |
| % pracujących w przemyśle | 5,2 | 23,0 | 47,2 | 0,30 | 0,18 |
| kapitał zagraniczny na mieszk. [zł] | 0 | 2513 | 104 971 | 1,98 | 4,90 |
| inwestycje na mieszk. [zł] | 516 | 3912 | 77 677 | 1,08 | 7,15 |
| produkcja sprzedana na mieszk. [zł] | 2023 | 35 071 | 268 554 | 0,82 | 2,28 |
| gęstość zaludnienia [os./km²] | 18 | 88 | 3604 | 1,77 | 2,60 |
| % z wyższym wykształceniem | 13,1 | 18,3 | 47,4 | 0,29 | 1,85 |
| mediana wieku [lata] | 36,6 | 43,8 | 49,4 | 0,04 | -0,10 |
| % w wieku produkcyjnym | 53,1 | 58,0 | 61,2 | 0,02 | -0,29 |

CV to współczynnik zmienności (odchylenie standardowe / średnia). Pełna tabela dla wszystkich cech jest w notebooku.

**Zmienna objaśniana.** Płace różnią się między powiatami mało (CV = 0,11), ale ich rozkład ma długi prawy ogon. Powyżej górnej granicy reguły 1,5 × IQR (8834 zł) jest 25 powiatów. Większość da się przypisać do trzech grup:
- duże miasta (Warszawa, Kraków, Gdańsk, Katowice, Poznań, Wrocław),
- powiaty kojarzone z jednym dużym zakładem (górnictwo, energetyka, rafineria),
- okolice Warszawy i Wrocławia (pruszkowski, warszawski zachodni, grodziski, wrocławski).

Nie wszystko umiemy wytłumaczyć, np. wysokiej płacy w rolniczym powiecie poddębickim.

Logarytm zmniejsza skośność tylko z 2,9 do 2,0. Częściowo odpowiadają za to dwa najwyższe powiaty: bez nich skośność po logarytmie wynosi 1,4. Wszystkie wartości płacy mają w BDL kod zwykłej wartości, więc nie mamy podstaw uznać skrajnych za błędy i ich nie usuwamy.

![Rozkład wynagrodzenia](figures/2_wynagrodzenie_rozklad.png)

**Cechy.** Cechy gospodarcze mają ogromny rozrzut: gęstość zaludnienia różni się między powiatami 200-krotnie, inwestycje 150-krotnie, produkcja 130-krotnie. Ich rozkłady są silnie skośne. Cechy demograficzne są prawie stałe (CV 0,02-0,04), ale po standaryzacji to nie przeszkadza.

Przyjęliśmy jedną regułę przekształcania: logarytmujemy `log(1 + x)` cechę, jeśli nie ma wartości ujemnych, ma skośność powyżej 1, a logarytm zmniejsza jej skośność co najmniej o połowę. Udziałów procentowych nie logarytmujemy. Reguła wybrała 12 cech, m.in. kapitał zagraniczny, inwestycje, produkcję, gęstość i liczbę lekarzy.

![Logarytm wyrównuje rozkłady](figures/2_log_przed_po.png)

**Miasta na prawach powiatu** różnią się od powiatów ziemskich pod wieloma względami. Mają medianę płac o 857 zł wyższą niż powiaty ziemskie, ok. 19 razy większą medianę gęstości zaludnienia, 3 razy więcej lekarzy i prawie nie mają pracujących w rolnictwie (mediana 1,1% wobec 11,6%). Najwyższa płaca w kraju jest jednak w powiecie ziemskim (lubińskim).

![Miasta na prawach powiatu a powiaty ziemskie](figures/2_npp_cechy.png)

## 4. Zależności między danymi

Zależności liczymy na cechach po przekształceniach z sekcji 2 i 3, stosując dwie miary korelacji. Korelacja Pearsona mierzy zależność liniową, a Spearmana dowolną zależność monotoniczną i jest odporna na wartości odstające. Każdą liczymy dla wszystkich powiatów i osobno dla powiatów ziemskich, żeby oddzielić efekt samych cech od różnicy „miasto vs reszta”.

![Korelacje cech z wynagrodzeniem](figures/3_korelacje_z_placa.png)

**Najsilniej z płacą wiążą się** (korelacja Spearmana): mały udział rolnictwa (-0,57), kapitał zagraniczny (0,56), % osób z wyższym wykształceniem (0,53), udział usług rynkowych (0,53), inwestycje (0,51) i liczba lekarzy (0,51).

**Bez miast większość korelacji słabnie, w tym wszystkie najsilniejsze.** Część zależności to więc różnica między miastami a resztą. Spośród cech najsilniej związanych z płacą najmniej tracą: kapitał zagraniczny (0,47 wśród powiatów ziemskich), inwestycje (0,41) i produkcja (0,38). Saldo migracji przeciwnie zyskuje (z 0,13 do 0,25). Naszym zdaniem to efekt przedmieść dużych miast.

**Kapitał zagraniczny** ma dane tylko dla 238 powiatów. Na tych samych 238 powiatach silniej wypadają m.in. rolnictwo (-0,70), usługi rynkowe (0,67) i wyższe wykształcenie (0,66), więc nie możemy powiedzieć, że kapitał jest najważniejszy.

**Udział przemysłu.** Udział pracujących w przemyśle nie wiąże się z płacą: korelacja Spearmana wynosi 0,00 dla wszystkich powiatów i 0,11 dla ziemskich. Powiat kępiński ma najwyższy w Polsce udział przemysłu (47%) i drugą najniższą płacę w kraju. Być może chodzi o to, że do przemysłu zalicza się i górnictwo z energetyką, i przetwórstwo, ale w zbiorze nie ma podziału na branże i tego nie sprawdzimy. Z płacą wyraźniej wiąże się produkcja sprzedana na mieszkańca (0,38 wśród ziemskich), choć i tu są wyjątki.

![Udział przemysłu a produkcja sprzedana](figures/3_paradoks_przemyslu.png)

**Geografia.** Płace w powiatach ziemskich różnią się istotnie między województwami (test Kruskala-Wallisa, p = 2·10⁻¹¹). Wschód jako całość zarabia mniej: mediana 7189 zł wobec 7403 zł w reszcie kraju (test Manna-Whitneya, p < 0,001). Nie jest to jednak prosty podział:
- najniższe mediany mają lubelskie, warmińsko-mazurskie i podkarpackie, ale tuż za nimi są małopolskie, kujawsko-pomorskie, wielkopolskie i łódzkie,
- podlaskie i świętokrzyskie są powyżej mediany powiatów ziemskich,
- najwyższe płace mają dolnośląskie, lubuskie, śląskie i opolskie.

Wśród powiatów ziemskich wielkopolskie ma najniższe bezrobocie (mediana 3,6%), a płace należą tam do niższych. Nie pasuje to do naszego założenia, że płace są niskie tam, gdzie brakuje pracy.

![Płace według województw](figures/3_place_wojewodztwa.png)

**Współliniowość.** Kilka grup cech niesie podobną informację:
- cechy „miejskości”: gęstość, % w miastach, lekarze, wyższe wykształcenie, firmy 50+ (korelacje od 0,4 do 0,8),
- demografia: mediana wieku i przyrost naturalny (-0,88),
- udziały sektorów: rolnictwo i usługi rynkowe (-0,81).

Współczynnik inflacji wariancji (VIF) przekracza 10 dla gęstości (12,5), rolnictwa (12,1) i usług rynkowych (11,6). Udziały sektorów sumują się do 100%, więc w modelu jeden z nich (usługi publiczne) usuwamy. Pozostałych cech na razie nie usuwamy ręcznie. Przy współliniowości powinna pomóc regularyzacja, którą sprawdzimy w etapie 2.

![Korelacje między cechami](figures/3_macierz_korelacji.png)

## 5. Wnioski i hipoteza badawcza

Nasze przypuszczenia z etapu wyboru cech wypadły tak (korelacje Spearmana: wszystkie powiaty / tylko ziemskie):

| Grupa | Czego się spodziewaliśmy | Co widać w danych |
|---|---|---|
| Struktura gospodarki | przemysł i duże firmy płacą więcej niż rolnictwo | zgadza się dla rolnictwa (-0,57 / -0,43), dla firm 50+ umiarkowany związek (0,42 / 0,24), dla udziału przemysłu brak związku |
| Rynek pracy | gdzie brakuje pracy, płace są niższe | umiarkowany związek (bezrobocie -0,40 / -0,27), wielkopolskie nie pasuje |
| Przedsiębiorczość | więcej firm to wyższe płace | umiarkowany związek (0,44 / 0,31) |
| Urbanizacja | miasta płacą więcej | zgadza się (mediana wyższa o 857 zł), ale zakresy się nakładają |
| Demografia | młodsza ludność to wyższe płace | wyszło odwrotnie (mediana wieku 0,22 / 0,15) |
| Kapitał ludzki | więcej osób z wyższym wykształceniem to wyższe płace | zgadza się (0,53 / 0,39) |
| Geografia | wschód zarabia mniej | zgadza się częściowo (mediana niższa o ok. 210 zł), podlaskie i świętokrzyskie odstają |

**Hipoteza badawcza.** Bierzemy pięć cech o najsilniejszej korelacji z płacą i udział przemysłu. Lekarzy i gęstość zaludnienia pomijamy, bo wśród powiatów ziemskich ich korelacje (0,33 i 0,20) są słabsze niż każdej z pięciu wybranych cech (co najmniej 0,37).

> Przeciętne wynagrodzenie jest wyższe tam, gdzie mniej osób pracuje w rolnictwie, a więcej w usługach rynkowych. Rośnie też wraz z udziałem osób z wyższym wykształceniem oraz z inwestycjami i kapitałem zagranicznym na mieszkańca. Sam udział pracujących w przemyśle nie ma większego znaczenia.

Spodziewamy się, że te zależności utrzymają się po uwzględnieniu województwa i tego, czy powiat jest miastem. Hipotezę uznamy za potwierdzoną w etapie 2, jeśli:
1. Usługi rynkowe, wykształcenie, inwestycje i kapitał zagraniczny dostaną współczynniki dodatnie, a rolnictwo ujemny.
2. Po dodaniu flagi miasta i województwa te znaki się nie zmienią, a Lasso nie wyzeruje tych cech.
3. Po standaryzacji współczynnik przy udziale przemysłu będzie co do modułu mniejszy niż przy każdej z tych pięciu cech.

**Ograniczenia.**
- Mamy przekrój jednego roku, więc pokazujemy współwystępowanie, a nie przyczynowość.
- Zmienna objaśniana pomija firmy do 9 pracujących.
- Zakładamy, że płaca opisuje miejsce pracy, a część cech, np. wykształcenie, dotyczy mieszkańców.
- Wykształcenie pochodzi ze spisu z 2021 roku, pozostałe cechy z 2024.
- Braki danych nie wyglądają na losowe, a uzupełnienie medianą jest kompromisem.
