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

def test_read():
    assert 1 == 1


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


def test_update():
    assert 1 == 1

def test_readOf():
    assert 1 == 1