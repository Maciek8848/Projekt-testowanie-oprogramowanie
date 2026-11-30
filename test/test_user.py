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

def test_verify():
    assert 1 == 1