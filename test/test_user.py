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
    result = db.user.read()

    assert len(result) == 1
    assert result[0][1] == "jan"


def test_create_empty_login():
    with pytest.raises(TypeError):
        db.user.create("", "123")


def test_create_empty_password():
    with pytest.raises(TypeError):
        db.user.create("jan", "")


def test_create_duplicate():
    db.user.create("jan", "123")
    result = db.user.create("jan", "456")

    assert result[1] == db.user.statusCode.EXIST

@pytest.mark.parametrize(
    "ids, login, name, exp",
    [
        ([1,3], True, False, [(1,"a"),(3,"c")]),
        ([1,4], True, False, [(1,"a")]),
        (None, False, False, [(1,), (2,), (3,)]),
        ([1,2], False, True, [(1, 'aa'), (2, 'b')]),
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