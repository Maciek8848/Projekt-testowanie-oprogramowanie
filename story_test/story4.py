from pytest_bdd import given, when, then, scenarios, parsers
import pytest
import database as db
from src import kamil

scenarios("../feature/kamil.feature")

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

@given(parsers.parse('istnieje autor "{autor}" i recenzent "{recenzent}"'))
def uzytkownicy(ctx, autor, recenzent):
    ctx["autor"], _ = db.user.create(autor, "haslo")
    ctx["recenzent"], _ = db.user.create(recenzent, "haslo")

@given(parsers.parse('autor zgłosił czasopismo "{tresc}"'))
def zgloszone_czasopismo(ctx, tresc):
    ctx["paper"], _ = db.paper.create(ctx["autor"], tresc)

@given(parsers.parse('recenzent napisał recenzję "{tresc}"'))
def napisana_recenzja(ctx, tresc):
    ctx["review"], _ = db.review.create(ctx["paper"], ctx["recenzent"], tresc)

@given("recenzja jest oznaczona jako zakończona")
def zakonczona_recenzja(ctx):
    kamil.zakoncz_recenzje(ctx["recenzent"], ctx["review"])

@given("redaktor zaakceptował czasopismo")
def zaakceptowane(ctx):
    kamil.podejmij_decyzje(ctx["paper"], True)


@when("recenzent pobiera szczegóły czasopisma")
def pobierz_szczegoly(ctx):
    _wykonaj(ctx, kamil.szczegoly_czasopisma, ctx["paper"])

@when("recenzent oznacza recenzję jako zakończoną")
def recenzent_konczy(ctx):
    _wykonaj(ctx, kamil.zakoncz_recenzje, ctx["recenzent"], ctx["review"])

@when("autor próbuje oznaczyć recenzję jako zakończoną")
def autor_konczy(ctx):
    _wykonaj(ctx, kamil.zakoncz_recenzje, ctx["autor"], ctx["review"])

@when("redaktor akceptuje czasopismo")
def akceptuj(ctx):
    _wykonaj(ctx, kamil.podejmij_decyzje, ctx["paper"], True)

@when("redaktor odrzuca czasopismo")
def odrzuc(ctx):
    _wykonaj(ctx, kamil.podejmij_decyzje, ctx["paper"], False)

@when("redaktor publikuje czasopismo")
def publikuj(ctx):
    _wykonaj(ctx, kamil.opublikuj, ctx["paper"])


@then(parsers.parse('widzi treść "{tresc}"'))
def widzi_tresc(ctx, tresc):
    assert ctx["blad"] is None
    assert ctx["wynik"]["tresc"] == tresc

@then(parsers.parse('widzi autora "{autor}"'))
def widzi_autora(ctx, autor):
    assert ctx["wynik"]["autor"] == autor
    assert ctx["wynik"]["autor_id"] == ctx["autor"]

@then(parsers.parse('widzi status "{status}"'))
def widzi_status(ctx, status):
    assert ctx["wynik"]["status"] == status

@then("recenzja jest zakończona")
def recenzja_zakonczona(ctx):
    assert ctx["blad"] is None
    assert kamil.czy_recenzja_zakonczona(ctx["review"]) is True

@then("recenzja nie jest zakończona")
def recenzja_niezakonczona(ctx):
    assert kamil.czy_recenzja_zakonczona(ctx["review"]) is False

@then(parsers.parse('pojawia się błąd "{komunikat}"'))
def blad(ctx, komunikat):
    assert ctx["blad"] == komunikat

@then(parsers.parse('status czasopisma to "{status}"'))
def status_czasopisma(ctx, status):
    assert kamil.szczegoly_czasopisma(ctx["paper"])["status"] == status
