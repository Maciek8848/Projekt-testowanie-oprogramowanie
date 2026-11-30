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


def test_update():
    assert 1 == 1

def test_readOf():
    assert 1 == 1