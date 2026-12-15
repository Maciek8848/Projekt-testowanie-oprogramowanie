Feature: features3

Background:
Given istnieje autor "autor" i recenzent "recenzent"
And istnieje drugi recenzent "recenzent2"
And autor zgłosił czasopismo "Moja praca"

Scenario: redaktor zaprasza recenzentów do recenzji
When redaktor zaprasza recenzenta i drugiego recenzenta do recenzji
Then recenzent ma 1 zaproszenie
And drugi recenzent ma 1 zaproszenie

Scenario: recenzent bez zaproszenia nie widzi zaproszeń
Then recenzent ma 0 zaproszeń

Scenario: recenzent akceptuje zaproszenie
Given recenzent został zaproszony do recenzji
When recenzent akceptuje zaproszenie
Then status recenzji to "in_progress"
And recenzent ma 0 zaproszeń

Scenario: recenzent odrzuca zaproszenie
Given recenzent został zaproszony do recenzji
When recenzent odrzuca zaproszenie
Then status recenzji to "rejected"
And recenzent ma 0 zaproszeń

Scenario: recenzent widzi czasopisma, do których jest przydzielony
Given recenzent napisał recenzję "Dobra praca"
When recenzent pobiera recenzowane czasopisma
Then lista recenzji zawiera "Dobra praca"

Scenario: recenzent edytuje swoją recenzję
Given recenzent napisał recenzję "Dobra praca"
When recenzent zmienia recenzję na "Bardzo dobra praca"
Then treść recenzji to "Bardzo dobra praca"

Scenario: recenzent usuwa swoją recenzję
Given recenzent napisał recenzję "Dobra praca"
When recenzent usuwa recenzję
Then pojawia się błąd "Recenzent nie jest przypisany do czasopisma" po próbie pobrania recenzji
