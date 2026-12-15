Feature: artur

Scenario: zgloszenie czasopisma
Given urzytkownik istnieje
When podane będą dane czasopisma
Then czasopismo jest zgloszone

Scenario: stan czasopisam
Given urzytkownik istnieje
And czasopismo istnieje
When odczytanie stanu czasopisma
Then status czasopisma to pending

Scenario: edycja czasopisma
Given urzytkownik istnieje
And czasopismo istnieje
And urzytkownik jest autorem
When podanie nowego tekstu
Then tekst czasopisa sie zmienil

Scenario: wycofanie czasopisma
Given urzytkownik istnieje
And czasopismo istnieje
And urzytkownik jest autorem
And status czasopisma to pending
When urzytkownik wycofa czasopisam
Then nie ma czasopisma

Scenario: zobaczenie recenzji
Given urzytkownik istnieje
And czasopismo istnieje
And recenzja istnieje
When autor pobierze recenzje
Then recenzje są mozlie do odczytania