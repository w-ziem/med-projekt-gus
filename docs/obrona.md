# Obrona etapu 1: pytania i odpowiedzi

Ściąga do notebooka. Numery w nawiasach to sekcje, w których widać wynik.

## W 30 sekund
- **Pytanie:** z jakimi cechami powiatu wiąże się przeciętne wynagrodzenie brutto?
- **Dane:** 380 powiatów, rok 2024, GUS (BDL), zbiór zbudowany przez nas.
- **Wynik:** płace są wyższe tam, gdzie jest mniej rolnictwa, a więcej usług rynkowych, osób z wyższym wykształceniem, inwestycji i kapitału zagranicznego. Udział przemysłu nie ma związku z płacą.
- **Czego nie wiemy:** co jest przyczyną. Mamy korelacje z jednego roku.

## Dane
- **Skąd dane?** Z API Banku Danych Lokalnych GUS. Jeden wiersz to jeden powiat: 314 ziemskich i 66 miast na prawach powiatu.
- **Dlaczego 2024?** To ostatni rok, w którym są wszystkie cechy. Wyjątek: wykształcenie ze spisu 2021.
- **Dlaczego powiaty?** Województw jest tylko 16, to za mało na regresję. Dla gmin nie mamy wynagrodzeń.
- **Czego nie obejmuje płaca?** Mikrofirm, czyli firm do 9 pracujących.
- **Po co drugi plik CSV?** To dane przed czyszczeniem, z kodami GUS. Używamy go tylko w 0.1.
- **Dlaczego nie ma PIT i cen mieszkań?** Naszym zdaniem raczej wynikają z płac, niż je wyjaśniają.

## Braki (0.1 i 1)
- **Ile ich jest?** Są w 3 kolumnach: kapitał zagraniczny 142 (37%), dochody powiatu 66 (17%), produkcja 29 (8%).
- **Skąd wiecie, co jest zerem, a co brakiem?** Z kodu GUS przy wartości. Kod 91 to tajemnica statystyczna lub brak danych, kod 0 to prawdziwe zero.
- **Czy są losowe?** Przy kapitale raczej nie: powiaty bez danych są mniejsze, bardziej rolnicze i mają niższe płace (p < 0,001).
- **A przy produkcji?** Brakuje jej w 8 z 38 najlepiej płacących powiatów i w 21 z 342 pozostałych.
- **Dlaczego nie usunęliście wierszy?** Ubyłoby 154 z 380 powiatów, w tym 6 z 10 najlepiej płacących.
- **Co zamiast tego?** Mediana i flaga „brak danych”. Medianę policzymy tylko na danych treningowych.

## Zmienność (2)
- **Jak bardzo różnią się płace?** Mało: od 6138 do 13 673 zł, CV = 0,11. Rozkład ma długi prawy ogon.
- **Co to jest CV?** Odchylenie standardowe podzielone przez średnią. Pozwala porównać cechy w różnych jednostkach.
- **Co z wartościami odstającymi?** Powyżej 8834 zł (reguła 1,5 × IQR) jest 25 powiatów. W BDL mają kod zwykłej wartości, więc nie mamy podstaw uznać ich za błędy i zostają.
- **Po co logarytm?** 12 cech ma mocno skośny rozkład i kilka skrajnych powiatów zdominowałoby regresję.
- **Jak wybraliście te 12?** Regułą: brak wartości ujemnych, skośność powyżej 1, a logarytm zmniejsza ją co najmniej o połowę.
- **Dlaczego `log(1 + x)`?** Część cech ma zera, a logarytm z zera nie istnieje.

## Zależności (3)
- **Które cechy są najsilniejsze?** Rolnictwo -0,57, kapitał zagraniczny 0,56, wyższe wykształcenie 0,53, usługi rynkowe 0,53, inwestycje 0,51, lekarze 0,51.
- **Dlaczego Spearman?** Działa na rangach, więc jest odporny na wartości odstające i łapie każdą zależność monotoniczną. Pearson mierzy tylko liniową.
- **Dlaczego kapitał nie jest „najważniejszy”?** Ma dane tylko dla 238 powiatów. Na tych samych 238 silniejsze są m.in. rolnictwo (-0,70) i usługi rynkowe (0,67).
- **Po co osobno powiaty ziemskie?** Żeby sprawdzić, czy zależność nie wynika tylko z różnicy między miastami a resztą. Większość korelacji wtedy słabnie.
- **Co z przemysłem?** Korelacja 0,00. Powiat kępiński ma najwyższy udział przemysłu (47%) i drugą najniższą płacę.
- **Czy wschód zarabia mniej?** Tak, mediana 7189 zł wobec 7403 zł, ale podlaskie i świętokrzyskie są powyżej mediany.
- **Co to jest współliniowość?** Dwie cechy niosą podobną informację i regresja nie umie rozdzielić ich wpływu.
- **Co mówi VIF?** Ile razy rośnie wariancja współczynnika przez korelację z innymi cechami. Powyżej 10 mają gęstość, rolnictwo i usługi rynkowe.

## Testy
- **Mann-Whitney:** czy dwie grupy różnią się poziomem wartości. Nie wymaga rozkładu normalnego.
- **Kruskal-Wallis:** to samo dla więcej niż dwóch grup, u nas 16 województw.
- **Co znaczy p < 0,001?** Gdyby grupy się nie różniły, tak duża różnica zdarzyłaby się rzadziej niż raz na 1000 razy.

## Hipoteza i etap 2 (4)
- **Skąd hipoteza?** Z pięciu cech o najsilniejszej korelacji z płacą w 3.1. Do tego udział przemysłu, który nas zaskoczył.
- **Dlaczego nie ma w niej lekarzy?** Wśród powiatów ziemskich ich korelacja (0,33) jest słabsza niż każdej z pięciu wybranych cech (co najmniej 0,37). Tak samo gęstość (0,20).
- **A produkcja sprzedana?** Wśród ziemskich ma 0,38, ale dla wszystkich powiatów wypada słabiej (0,43).
- **Kiedy uznacie ją za potwierdzoną?** Gdy znaki współczynników będą zgodne z hipotezą, nie zmienią się po dodaniu miasta i województwa, a Lasso nie wyzeruje tych cech.
- **Czym różnią się Ridge i Lasso?** Obie karzą duże współczynniki. Ridge je zmniejsza, a Lasso część z nich zeruje.
- **Po co standaryzacja?** Kara zależy od wielkości współczynnika, a ta od jednostki cechy.
- **Dlaczego usuwacie usługi publiczne?** Pięć udziałów sumuje się do 100%, więc jeden wynika z pozostałych. Współczynniki reszty sektorów czyta się potem względem usług publicznych.
- **Czy sprawdzaliście już model?** Nie. Etap 1 to tylko analiza danych, a hipoteza jest przypuszczeniem do sprawdzenia.

## Co jest naszą opinią, a nie wynikiem
- KGHM, JSW i inne zakłady: wiedza spoza zbioru.
- Wysokie płace pod Warszawą i Wrocławiem przez firmy na obrzeżach: przypuszczenie.
- Środki z UE trafiające częściej do biedniejszych powiatów: przypuszczenie. Widzimy tylko słabą korelację (-0,17).
- Podział na Polskę Wschodnią (5 województw): nasz wybór.
- Zależności utrzymają się po uwzględnieniu województwa: przypuszczenie, nie sprawdzaliśmy tego.
- Płaca według miejsca pracy: założenie, definicji GUS nie potwierdziliśmy.
- Wysokiej płacy w powiecie poddębickim nie umiemy wyjaśnić.
