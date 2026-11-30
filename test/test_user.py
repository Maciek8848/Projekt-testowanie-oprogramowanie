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
    assert 1 == 1

statusCode = db._admin.statusCode


@pytest.fixture
def upd_db():
    db.user.create("jan", "haslo1")
    db.user.create("anna", "haslo2")
    return db.user


@pytest.mark.parametrize("kwargs, expected", [
    ({"newLogin": "janek"}, ("janek", "jan")),
    ({"newName": "Jan K"}, ("jan", "Jan K")),
    ({"newLogin": " janek ", "newName": " Jan "}, ("janek", "Jan")),  # strip
    ({}, ("jan", "jan")),
])
def test_update(upd_db, kwargs, expected):
    assert upd_db.update(1, **kwargs) == statusCode.SUCCESS
    assert upd_db.read() == [(1, *expected), (2, "anna", "anna")]


def test_update_password(upd_db):
    upd_db.update(1, newPassword="nowe")
    assert upd_db.verify("jan", "nowe") == (True, statusCode.SUCCESS)
    assert upd_db.verify("jan", "haslo1") == (False, statusCode.SUCCESS)


@pytest.mark.parametrize("id, kwargs, code", [
    (999, {"newName": "x"}, statusCode.NOT_EXIST),
    (1, {"newLogin": "anna"}, statusCode.EXIST),
])
def test_update_fail(upd_db, id, kwargs, code):
    assert upd_db.update(id, **kwargs) == code
    assert upd_db.read() == [(1, "jan", "jan"), (2, "anna", "anna")]


@pytest.mark.parametrize("field", ["newLogin", "newPassword", "newName"])
@pytest.mark.parametrize("bad", ["", "   ", 123])
def test_update_invalid(upd_db, field, bad):
    with pytest.raises(TypeError):
        upd_db.update(1, **{field: bad})

def test_verify():
    assert 1 == 1