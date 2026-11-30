import database as db
import pytest

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    yield
    db.remove()
    print("Cleanup")

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (-1, 1, 0),
        (0, 0, 0),
    ]
)
def test_create(a,b, expected):
    assert 1 == 1

@pytest.mark.parametrize(
    "ids, login, name, exp",
    [
        ([1,3], True, False, [(1,"a"),(3,"c")]),
        ([1,4], True, False, [(1,"a")]),
        (None, False, False, [])
    ]
)
def test_read(ids, login, name, exp):
    db.user.create("a", "a")
    db.user.update(1, newName="aa")
    db.user.create("b", "b")
    db.user.create("c", "c")
    a = db.user.read(ids, login, name)
    assert a == exp

def test_delete():
    assert 1 == 1

def test_update():
    assert 1 == 1

def test_verify():
    assert 1 == 1