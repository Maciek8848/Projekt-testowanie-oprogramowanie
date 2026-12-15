Feature: Funkcje autora i uzytkownika

  Scenario: Autor widzi recenzentow swojego czasopisma
    Given autor ma czasopismo z recenzjami
    When autor wyswietla recenzentow
    Then widzi liste recenzentow

  Scenario: Autor poprawia czasopismo na podstawie recenzji
    Given autor ma czasopismo do poprawy
    When autor poprawia czasopismo
    Then zapisana jest poprawiona tresc

  Scenario: Autor usuwa swoje czasopismo
    Given autor ma czasopismo do usuniecia
    When autor usuwa czasopismo
    Then czasopismo i jego recenzje sa usuniete

  Scenario: Uzytkownik widzi czasopisma innych osob
    Given uzytkownik i czasopisma roznych autorow
    When uzytkownik wyswietla cudze czasopisma
    Then widzi tylko czasopisma innych autorow

  Scenario: Uzytkownik widzi recenzje czasopisma innej osoby
    Given uzytkownik ma dostep do cudzego czasopisma z recenzja
    When uzytkownik wyswietla recenzje cudzego czasopisma
    Then widzi recenzje cudzego czasopisma
