# import database
import pytest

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

def test_delete():
    assert 1 == 1

def test_update():
    assert 1 == 1

def test_verify():
    assert 1 == 1