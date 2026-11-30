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

# @pytest.mark.parametrize(
#     "a, b, expected",
#     [
#         (2, 3, 5),
#         (10, 5, 15),
#         (-1, 1, 0),
#         (0, 0, 0),
#     ]
# )
def test_read():
    assert 1 == 1

def test_delete():
    assert a == 1

def test_update():
    assert 1 == 1

def test_verify():
    assert 1 == 1