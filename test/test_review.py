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
    "ids, content, paper_id, autor_id, exp",
    [
        (None, False, False, False, [(1,),(2,)]),
        #([1], True, True, True, [(1,"ggg",2,1)]),
        (None, False, False, False, [(1,),(2,)]),
    ]
)
def test_read(ids, content, paper_id, autor_id, exp):
    db.user.create("a", "a") # 1
    db.user.create("b", "b") # 2
    db.paper.create(1, "aa") # 1
    db.paper.create(2, "bb") # 2
    db.review.create(1,2, "ggg")
    db.review.create(2,2, "yyy")
    a = db.review.read(ids, content, paper_id, autor_id)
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
    db.review.create(1, 2, "dobra")
    db.review.create(2, 1, "inna")
    return db.review


# read() zwraca: (id, content, id_autor, id_paper)
@pytest.mark.parametrize("kwargs, expected", [
    ({"newContent": "nowa"}, ("nowa", 2, 1)),
    ({"newPaperId": 2}, ("dobra", 2, 2)),
    ({"newAutorId": 1}, ("dobra", 1, 1)),
    ({"newContent": "nowa", "newPaperId": 2, "newAutorId": 1}, ("nowa", 1, 2)),
    ({}, ("dobra", 2, 1)),
])
def test_update(upd_db, kwargs, expected):
    assert upd_db.update(1, **kwargs) == statusCode.SUCCESS
    assert upd_db.read() == [(1, *expected), (2, "inna", 1, 2)]


def test_update_not_existing(upd_db):
    assert upd_db.update(999, newContent="x") == statusCode.NOT_EXIST

def test_readOf():
    assert 1 == 1