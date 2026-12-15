from pytest_bdd import given, when, then, scenarios, parsers
import pytest
import database as db
from src import features3

scenarios("../feature/story3.feature")

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    yield
    db.remove()

@pytest.fixture
def ctx():
    return {"blad": None}

def _wykonaj(ctx, f, *args):
    try:
        ctx["wynik"] = f(*args)
    except Exception as e:
        ctx["blad"] = str(e)

def _review_id(recenzent_id):
    return db.review.readOf(autor_id=recenzent_id)[0]

def _status(review_id):
    return db.review.read([review_id], content=False, paper_id=False, autor_id=False)[0][1]

def _ile_zaproszen(recenzent_id):
    return len(features3.pobierz_czasopisma_z_zaproszeniem(recenzent_id))


# ---------- Given ----------
@given(parsers.parse('istnieje autor "{autor}" i recenzent "{recenzent}"'))
def uzytkownicy(ctx, autor, recenzent):
    ctx["autor"], _ = db.user.create(autor, "haslo")
    ctx["recenzent"], _ = db.user.create(recenzent, "haslo")

@given(parsers.parse('istnieje drugi recenzent "{recenzent}"'))
def drugi_recenzent(ctx, recenzent):
    ctx["recenzent2"], _ = db.user.create(recenzent, "haslo")

@given(parsers.parse('autor zgłosił czasopismo "{tresc}"'))
def zgloszone_czasopismo(ctx, tresc):
    ctx["paper"], _ = db.paper.create(ctx["autor"], tresc)

@given("recenzent został zaproszony do recenzji")
def zaproszony(ctx):
    features3.wyslij_zaproszenia_do_recenzji([ctx["recenzent"]], ctx["paper"])
    ctx["review"] = _review_id(ctx["recenzent"])

@given(parsers.parse('recenzent napisał recenzję "{tresc}"'))
def napisana_recenzja(ctx, tresc):
    ctx["review"], _ = db.review.create(ctx["paper"], ctx["recenzent"], tresc)


# ---------- When ----------
@when("redaktor zaprasza recenzenta i drugiego recenzenta do recenzji")
def zapros_dwoch(ctx):
    _wykonaj(ctx, features3.wyslij_zaproszenia_do_recenzji,
             [ctx["recenzent"], ctx["recenzent2"]], ctx["paper"])

@when("recenzent akceptuje zaproszenie")
def akceptuje(ctx):
    _wykonaj(ctx, features3.zaakceptuj_zaproszenie, ctx["review"])

@when("recenzent odrzuca zaproszenie")
def odrzuca(ctx):
    _wykonaj(ctx, features3.odrzuc_zaproszenie, ctx["review"])

@when("recenzent pobiera recenzowane czasopisma")
def pobiera_recenzowane(ctx):
    _wykonaj(ctx, features3.pobierz_recenzowane_czasopisma, ctx["recenzent"])

@when(parsers.parse('recenzent zmienia recenzję na "{tresc}"'))
def zmienia_recenzje(ctx, tresc):
    _wykonaj(ctx, features3.zapisz_recenzje, ctx["review"], tresc)

@when("recenzent usuwa recenzję")
def usuwa_recenzje(ctx):
    _wykonaj(ctx, features3.usun_recenzje, ctx["review"])


# ---------- Then ----------
@then(parsers.parse("recenzent ma {n:d} zaproszenie"))
@then(parsers.parse("recenzent ma {n:d} zaproszeń"))
def recenzent_zaproszenia(ctx, n):
    assert ctx["blad"] is None
    assert _ile_zaproszen(ctx["recenzent"]) == n

@then(parsers.parse("drugi recenzent ma {n:d} zaproszenie"))
def drugi_recenzent_zaproszenia(ctx, n):
    assert _ile_zaproszen(ctx["recenzent2"]) == n

@then(parsers.parse('status recenzji to "{status}"'))
def status_recenzji(ctx, status):
    assert ctx["blad"] is None
    assert _status(ctx["review"]) == status

@then(parsers.parse('lista recenzji zawiera "{tresc}"'))
def lista_zawiera(ctx, tresc):
    assert ctx["blad"] is None
    assert tresc in ctx["wynik"]

@then(parsers.parse('treść recenzji to "{tresc}"'))
def tresc_recenzji(ctx, tresc):
    assert ctx["blad"] is None
    assert features3.pobierz_recenzje(ctx["review"]) == tresc

@then(parsers.parse('pojawia się błąd "{komunikat}" po próbie pobrania recenzji'))
def blad_po_usunieciu(ctx, komunikat):
    assert ctx["blad"] is None  # samo usunięcie się udało
    with pytest.raises(Exception) as e:
        features3.pobierz_recenzje(ctx["review"])
    assert str(e.value) == komunikat
