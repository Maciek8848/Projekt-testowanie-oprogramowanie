import database as db
from database import user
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

    assert result[1] == db.statusCode.EXIST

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


def test_delete_existing_user():
    result, code = user.create("testuser", "password123")
    assert code == user.statusCode.SUCCESS

    users = user.read()
    assert len(users) == 1

    user_id = users[0][0]

    result = user.delete(user_id)

    assert result == user.statusCode.SUCCESS
    assert user.read() == []


def test_delete_non_existing_user():
    result = user.delete(1)

    assert result == user.statusCode.NOT_EXIST


def test_delete_one_of_multiple_users():
    user.create("user1", "password1")
    user.create("user2", "password2")
    user.create("user3", "password3")

    users_before = user.read()
    assert len(users_before) == 3

    user_id = users_before[1][0]

    result = user.delete(user_id)

    assert result == user.statusCode.SUCCESS

    users_after = user.read()

    assert len(users_after) == 2
    assert all(user[0] != user_id for user in users_after)


def test_delete_same_user_twice():
    user.create("testuser", "password123")

    users = user.read()
    user_id = users[0][0]

    first_result = user.delete(user_id)
    second_result = user.delete(user_id)

    assert first_result == user.statusCode.SUCCESS
    assert second_result == user.statusCode.NOT_EXIST


# (usunięcie użytkownika nie usuwa pozostałych)
def test_delete_preserves_other_users():
    user.create("user1", "password1")
    user.create("user2", "password2")

    users = user.read()
    first_id = users[0][0]
    second_id = users[1][0]

    result = user.delete(first_id)

    assert result == user.statusCode.SUCCESS

    remaining_users = user.read()

    assert len(remaining_users) == 1
    assert remaining_users[0][0] == second_id


def test_update():
    assert 1 == 1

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
    assert upd_db.update(1, **kwargs) == db.statusCode.SUCCESS
    assert upd_db.read() == [(1, *expected), (2, "anna", "anna")]


def test_update_password(upd_db):
    upd_db.update(1, newPassword="nowe")
    assert upd_db.verify("jan", "nowe") == (True, db.statusCode.SUCCESS)
    assert upd_db.verify("jan", "haslo1") == (False, db.statusCode.SUCCESS)


@pytest.mark.parametrize("id, kwargs, code", [
    (999, {"newName": "x"}, db.statusCode.NOT_EXIST),
    (1, {"newLogin": "anna"}, db.statusCode.EXIST),
])
def test_update_fail(upd_db, id, kwargs, code):
    assert upd_db.update(id, **kwargs) == code
    assert upd_db.read() == [(1, "jan", "jan"), (2, "anna", "anna")]


@pytest.mark.parametrize("field", ["newLogin", "newPassword", "newName"])
@pytest.mark.parametrize("bad", ["", "   ", 123])
def test_update_invalid(upd_db, field, bad):
    with pytest.raises(TypeError):
        upd_db.update(1, **{field: bad})

@pytest.mark.parametrize(
    "login, password, exp1, exp2",
    [
        ("a", "pass", True, db.statusCode.SUCCESS),
        ("a", "pas", False, db.statusCode.SUCCESS),
        ("b", "pas", False, db.statusCode.NOT_EXIST),
    ]
)
def test_verify(login, password, exp1, exp2):
    db.user.create("a", "pass")
    ans1, ans2 = db.user.verify(login, password)
    assert ans1 == exp1
    assert ans2 == exp2

@pytest.mark.parametrize(
    "login, password",
    [
        ("", "pass"),
        ("a", ""),
        ("a", "   "),
        ("b", None),
        (None, None),
    ]
)
def test_verify_error(login, password):
    try:
        db.user.verify(login, password)
        assert False
    except TypeError:
        assert True

