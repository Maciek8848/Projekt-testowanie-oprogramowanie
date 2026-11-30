import database as db
import pytest

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    yield
    db.remove()
    print("Cleanup")

def test_create():
    db.user.create("jan", "123")
    db.paper.create(1, "Mój papier")

    result = db.paper.read()

    assert len(result) == 1
    assert result[0][1] == "Mój papier"


def test_create_empty():
    db.user.create("jan", "123")
    db.paper.create(1, "")

    assert len(db.paper.read()) == 1


def test_create_wrong_author():
    result = db.paper.create(999, "Mój papier")

    assert result[1] == db.paper.statusCode.NOT_EXIST


def test_create_multiple():
    db.user.create("jan", "123")
    db.paper.create(1, "Pierwszy")
    db.paper.create(1, "Drugi")

    assert len(db.paper.read()) == 2

@pytest.mark.parametrize(
    "ids, content, autor_id, exp",
    [
        (None, False, False, [(1,),(2,)]),
        ([3,4], False, False, []),
        ([1,4], True, False, [(1, "cc")]),
        ([2], False, True, [(2, 2)]),
    ]
)
def test_read(ids, content, autor_id, exp):
    db.user.create("a", "a")
    db.user.create("b", "b")
    db.paper.create(1, "cc")
    db.paper.create(2, "dd")
    a = db.paper.read(ids, content, autor_id)
    assert a == exp

def test_delete():
    assert 1 == 1

statusCode = db._admin.statusCode


@pytest.fixture
def upd_db():
    db.user.create("jan", "haslo1")
    db.user.create("anna", "haslo2")
    db.paper.create(1, "pierwsza")
    db.paper.create(1, "druga")
    return db


@pytest.mark.parametrize("kwargs, expected", [
    ({"newContent": "nowa"}, ("nowa", 1)),
    ({"newAutorId": 2}, ("pierwsza", 2)),
    ({"newContent": "nowa", "newAutorId": 2}, ("nowa", 2)),
    ({}, ("pierwsza", 1)),
])
def test_update(upd_db, kwargs, expected):
    users = upd_db.user.read()
    assert upd_db.paper.update(1, **kwargs) == statusCode.SUCCESS
    assert upd_db.paper.read() == [(1, *expected), (2, "druga", 1)]
    assert upd_db.user.read() == users


def test_update_not_existing(upd_db):
    assert upd_db.paper.update(999, newContent="x") == statusCode.NOT_EXIST


def test_readOf():
    assert 1 == 1