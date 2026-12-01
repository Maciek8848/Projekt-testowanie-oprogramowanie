import database as db
from database import paper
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


def test_delete_existing_paper():
    user_id = db.user.create("testuser", "password123")[0]

    result, code = paper.create(user_id, "abc")
    assert code == paper.statusCode.SUCCESS

    papers = paper.read()
    assert len(papers) == 1

    paper_id = papers[0][0]

    result = paper.delete(paper_id)

    assert result == paper.statusCode.SUCCESS
    assert paper.read() == []


def test_delete_non_existing_paper():
    result = paper.delete(1)

    assert result == paper.statusCode.NOT_EXIST


def test_delete_one_of_multiple_papers():
    user_id = db.user.create("testuser", "password123")[0]

    paper.create(user_id, "abc")
    paper.create(user_id, "def")
    paper.create(user_id, "ghi")

    papers_before = paper.read()
    assert len(papers_before) == 3

    paper_id = papers_before[1][0]

    result = paper.delete(paper_id)

    assert result == paper.statusCode.SUCCESS

    papers_after = paper.read()

    assert len(papers_after) == 2
    assert all(p[0] != paper_id for p in papers_after)


def test_delete_same_paper_twice():
    user_id = db.user.create("testuser", "password123")[0]

    result, code = paper.create(user_id, "abc")
    assert code == paper.statusCode.SUCCESS

    first_result = paper.delete(result)
    second_result = paper.delete(result)

    assert first_result == paper.statusCode.SUCCESS
    assert second_result == paper.statusCode.NOT_EXIST


# (usunięcie paper nie usuwa pozostałych)
def test_delete_preserves_other_papers():
    user_id = db.user.create("testuser", "password123")[0]

    paper.create(user_id, "abc")
    paper.create(user_id, "def")

    papers = paper.read()
    first_id = papers[0][0]
    second_id = papers[1][0]

    result = paper.delete(first_id)

    assert result == paper.statusCode.SUCCESS

    remaining_papers = paper.read()

    assert len(remaining_papers) == 1
    assert remaining_papers[0][0] == second_id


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

@pytest.mark.parametrize(
    "autor_id, exp",
    [
        (None, [1,2,3]),
        (1, [1,2]),
        (2, [3]),
        (3, []),
    ]
)
def test_readOf(autor_id, exp):
    db.user.create("a", "a")
    db.user.create("b", "b")
    db.paper.create(1, "cc")
    db.paper.create(1, "ee")
    db.paper.create(2, "dd")
    res = db.paper.readOf(autor_id)
    assert res == exp