import database as db
from database import review
import pytest

@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    yield
    db.remove()
    print("Cleanup")

statusCode = db.statusCode

def test_create():
    db.user.create("jan", "123")
    db.paper.create(1, "Mój papier")
    db.review.create(1, 1, "Dobra recenzja")

    result = db.review.read()

    assert len(result) == 1
    assert result[0][1] == "Dobra recenzja"

def test_create_wrong_paper():
    db.user.create("jan", "123")

    result = db.review.create(999, 1, "Recenzja")

    assert result[1] == statusCode.NOT_EXIST

def test_create_wrong_author():
    db.user.create("jan", "123")
    db.paper.create(1, "Mój papier")

    result = db.review.create(1, 999, "Recenzja")

    assert result[1] == statusCode.NOT_EXIST

def test_create_multiple():
    db.user.create("jan", "123")
    db.paper.create(1, "Mój papier")

    db.review.create(1, 1, "Pierwsza recenzja")
    db.review.create(1, 1, "Druga recenzja")

    assert len(db.review.read()) == 2

@pytest.mark.parametrize(
    "ids, content, paper_id, autor_id, exp",
    [
        (None, False, False, False, [(1,),(2,)]),
        (None, True, True, True, [(1,"ggg",1,2),(2,"yyy",2,2)]),
        (None, False, True, False, [(1,1),(2,2)]),
        ([4], True, True, True, []),
        ([1,6], True, True, True, [(1,"ggg",1,2)]),
    ]
)
def test_read(ids, content, paper_id, autor_id, exp):
    db.user.create("a", "a") # 1
    db.user.create("b", "b") # 2
    db.paper.create(1, "aa") # 1
    db.paper.create(2, "bb") # 2
    db.review.create(1,2, "ggg") # 1
    db.review.create(2,2, "yyy") # 2
    a = db.review.read(ids, content, paper_id, autor_id)
    assert a == exp

def test_delete_existing_review():
    user_id = db.user.create("testuser", "password123")[0]
    paper_id = db.paper.create(user_id, "abc")[0]

    result, code = review.create(user_id, paper_id, "abc")
    assert code == review.statusCode.SUCCESS

    reviews = review.read()
    assert len(reviews) == 1

    result = review.delete(result)

    assert result == review.statusCode.SUCCESS
    assert review.read() == []

def test_delete_non_existing_review():
    result = review.delete(1)

    assert result == review.statusCode.NOT_EXIST

def test_delete_one_of_multiple_reviews():
    user_id = db.user.create("testuser", "password123")[0]
    paper_id = db.paper.create(user_id, "abc")[0]

    review.create(user_id, paper_id, "abc")
    review.create(user_id, paper_id, "def")
    review.create(user_id, paper_id, "ghi")

    reviews_before = review.read()
    assert len(reviews_before) == 3

    result = review.delete(2)

    assert result == review.statusCode.SUCCESS

    reviews_after = review.read()

    assert len(reviews_after) == 2
    assert all(r[0] != "def" for r in reviews_after)

def test_delete_same_review_twice():
    user_id = db.user.create("testuser", "password123")[0]
    paper_id = db.paper.create(user_id, "abc")[0]

    result, code = review.create(user_id, paper_id, "abc")
    assert code == review.statusCode.SUCCESS

    first_result = review.delete(result)
    second_result = review.delete(result)

    assert first_result == review.statusCode.SUCCESS
    assert second_result == review.statusCode.NOT_EXIST

def test_delete_preserves_other_reviews():
    user_id = db.user.create("testuser", "password123")[0]
    paper_id = db.paper.create(user_id, "abc")[0]

    review.create(user_id, paper_id, "abc")
    review.create(user_id, paper_id, "def")

    result = review.delete(1)

    assert result == review.statusCode.SUCCESS

    remaining_reviews = review.read()

    assert len(remaining_reviews) == 1
    assert remaining_reviews[0][1] == "def"

@pytest.fixture
def upd_db():
    db.user.create("jan", "haslo1")
    db.user.create("anna", "haslo2")
    db.paper.create(1, "pierwsza")
    db.paper.create(1, "druga")
    db.review.create(1, 2, "dobra")
    db.review.create(2, 1, "inna")
    return db.review

# read() zwraca: (id, content, id_paper, id_autor)
@pytest.mark.parametrize("kwargs, expected", [
    ({"newContent": "nowa"}, ("nowa", 1, 2)),
    ({"newPaperId": 2}, ("dobra", 2, 2)),
    ({"newAutorId": 1}, ("dobra", 1, 1)),
    ({"newContent": "nowa", "newPaperId": 2, "newAutorId": 1}, ("nowa", 2, 1)),
    ({}, ("dobra", 1, 2)),
])
def test_update(upd_db, kwargs, expected):
    assert upd_db.update(1, **kwargs) == statusCode.SUCCESS
    assert upd_db.read() == [(1, *expected), (2, "inna", 2, 1)]

def test_update_not_existing(upd_db):
    assert upd_db.update(999, newContent="x") == statusCode.NOT_EXIST

@pytest.mark.parametrize(
    "paper_id, autor_id, exp",
    [
        (None, None, [1,2,3]),
        (2, None, [2,3]),
        (None, 2, [1,2]),
        (2, 2, [2]),
    ]
)
def test_readOf(paper_id, autor_id, exp):
    db.user.create("a", "a") # 1
    db.user.create("b", "b") # 2
    db.paper.create(1, "aa") # 1
    db.paper.create(2, "bb") # 2
    db.review.create(1,2, "ggg") # 1
    db.review.create(2,2, "yyy") # 2
    db.review.create(2,1, "ttt") # 3
    res = db.review.readOf(paper_id, autor_id)
    assert res == exp