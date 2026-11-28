## Projektbeskrivning 
Den här projektet analyserar ett begränsat urval av data som innehåller flera faktorer som systoliskt blodtryck, rökstatus, ålder, vikt och kolesterol. 
Projektet består av två delar där i första delen används basfunktioner och statistiska metoder och in adra delen analysen genomförs med objektorienterad programmering, Welch t-test, Linear Regression. 

## Syfte 
Syftet är att: 
-analysera hälsodata 
-genomföra hypotesprövning 
-jämföra statistiska modeller 
-visualisera resultat 


## Frågor analsyrade i projektet 


1. Har rökare högre medel värde av blodtryck än icke-rökare? 
2. Hur påverkar ålder på blodtrycket? 
3. Hur påverkar ålder, vikt och kolesterol på blodtrycket ? 
Följande klasser ingår i projektet: 

HealthDataManager - läsa in dataset, bas funktioner 
HealthAnalyzer - genomför  statistiks analys samt kör en Welch t-test. 
BloodPressureModel - klassen som ansvara för linjär regression - både enkel och multipel 
HealthVisualizer - klassen för visualizering av data 

Motiveringen till metodvalet: 

- Ett ensidigt Welch t-test används eftersom det passar till data från olika grupper - i det här fallet rökare och icke rökare. 
Resultatet visar p-värdet = 0,326 som är större än signifikans 0,05 och nollhypotesen kan inte därmed förkastas. 
Enkel linjär regression och Multipel linjär regression används för att validera om ålder eller en kombination av ålder, vikt och kolesterål påverkar blodtryck. Resultaten av analysen visar att det finns en samband mellan dessa värden men inte tillräkligt för att stödja hypotesen att dessa variabler har påverkan på blodtryck. 

## Teknisk miljö

I den här projektet används Python 3.15.2
Fullständig teknisk beskrivning finns i requirments.txt