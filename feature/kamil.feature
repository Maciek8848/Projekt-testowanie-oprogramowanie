Feature: kamil - recenzent i redaktor

Background:
Given istnieje autor "autor" i recenzent "recenzent"
And autor zgłosił czasopismo "Moja praca"

Scenario: recenzent widzi szczegóły zgłoszonego czasopisma
When recenzent pobiera szczegóły czasopisma
Then widzi treść "Moja praca"
And widzi autora "autor"
And widzi status "pending"

Scenario: recenzent oznacza recenzję jako zakończoną
Given recenzent napisał recenzję "Dobra praca"
When recenzent oznacza recenzję jako zakończoną
Then recenzja jest zakończona

Scenario: recenzent nie może zakończyć cudzej recenzji
Given recenzent napisał recenzję "Dobra praca"
When autor próbuje oznaczyć recenzję jako zakończoną
Then pojawia się błąd "to nie jest twoja recenzja"
And recenzja nie jest zakończona

Scenario: redaktor akceptuje czasopismo
Given recenzent napisał recenzję "Dobra praca"
And recenzja jest oznaczona jako zakończona
When redaktor akceptuje czasopismo
Then status czasopisma to "approved"

Scenario: redaktor odrzuca czasopismo
Given recenzent napisał recenzję "Słaba praca"
And recenzja jest oznaczona jako zakończona
When redaktor odrzuca czasopismo
Then status czasopisma to "rejected"

Scenario: redaktor nie może podjąć decyzji bez recenzji
When redaktor akceptuje czasopismo
Then pojawia się błąd "czasopismo nie ma recenzji"
And status czasopisma to "pending"

Scenario: redaktor nie może podjąć decyzji przed zakończeniem recenzji
Given recenzent napisał recenzję "Dobra praca"
When redaktor akceptuje czasopismo
Then pojawia się błąd "nie wszystkie recenzje są zakończone"
And status czasopisma to "pending"

Scenario: redaktor publikuje zaakceptowane czasopismo
Given recenzent napisał recenzję "Dobra praca"
And recenzja jest oznaczona jako zakończona
And redaktor zaakceptował czasopismo
When redaktor publikuje czasopismo
Then status czasopisma to "published"

Scenario: redaktor nie może opublikować niezaakceptowanego czasopisma
When redaktor publikuje czasopismo
Then pojawia się błąd "można opublikować tylko zaakceptowane czasopismo"
And status czasopisma to "pending"
