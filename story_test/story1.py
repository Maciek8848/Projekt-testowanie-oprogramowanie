from pytest_bdd import given, when, then, scenarios
import pytest
import database as db

scenarios("../feature/artur.feature")

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    print("setup")
    yield
    db.remove()
    print("Cleanup")

@given("urzytkownik istnieje")
def a(): print("a")

@when("podane będą dane czasopisma")
def b(): print("b")

@then("czasopismo jest zgloszone")
def c(): print("c")



@then("aa")
def aa(): print("aa")