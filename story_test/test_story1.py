from pytest_bdd import given, when, then, scenarios
import pytest
import database as db
from src import artur as src

scenarios("../feature/artur.feature")

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    print("setup")
    yield
    db.remove()
    print("Cleanup")

@given("urzytkownik istnieje", target_fixture="userId")
def addUser():
    id, _ = db.user.create("a", "a")
    return id
    
@when("podane będą dane czasopisma", target_fixture="paperId")
@given("czasopismo istnieje", target_fixture="paperId")
def addPaper(userId):
    return src.zglos_czasopismo(userId, "test paper")

@then("czasopismo jest zgloszone")
def findPaper(userId, paperId):
    read = db.paper.read([paperId])[0]
    assert read[1] == "test paper"
    assert read[2] == userId

@given("urzytkownik jest autorem")
def isAutor(userId, paperId):
    read = db.paper.read([paperId])[0]
    assert read[2] == userId

@when("odczytanie stanu czasopisma", target_fixture="status")
def getStatus(paperId):
    return src.uzystaj_status(paperId)

@then("status czasopisma to pending")
def properStatus(status):
    assert status == "pending"

@when("podanie nowego tekstu")
def nowyTest(paperId):
    text = src.pobiesz_czasopimo(paperId)
    text = text.replace("test", "edited")
    src.zapisz_czasopimo(paperId, text)

@then("tekst czasopisa sie zmienil")
def sprawdzText(paperId):
    text = src.pobiesz_czasopimo(paperId)
    assert text == "edited paper"

@given("status czasopisma to pending")
def paperIsPanding(paperId):
    assert src.uzystaj_status(paperId) == "pending"

@when("urzytkownik wycofa czasopisam")
def wycofanie(paperId):
    src.wycofaj_zgłoszenie(paperId)

@then("nie ma czasopisma")
def brakPaper(paperId):
    assert src.pobiesz_czasopimo(paperId) is None

@given("recenzja istnieje")
def createRevies(userId, paperId):
    db.review.create(paperId, userId, "revie1")
    db.review.create(paperId, userId, "revie2")

@when("autor pobierze recenzje", target_fixture="revieList")
def pobierzRecenzje(paperId):
    return src.uzystaj_recenzje(paperId)

@then("recenzje są mozlie do odczytania")
def sprawdzRecenzje(revieList):
    assert len(revieList) == 2
    assert "revie1" in revieList
    assert "revie2" in revieList