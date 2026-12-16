import pytest

# Sample login validation function
def login(username, password):

    if not username:
        return "Username is required"

    if not password:
        return "Password is required"

    if username == "admin" and password == "admin123":
        return "Login successful"

    return "Invalid username or password"


# Negative Test Cases

def test_empty_username():
    assert login("", "admin123") == "Username is required"


def test_empty_password():
    assert login("admin", "") == "Password is required"


def test_invalid_username():
    assert login("wronguser", "admin123") == "Invalid username or password"


def test_invalid_password():
    assert login("admin", "wrong123") == "Invalid username or password"


def test_both_fields_empty():
    assert login("", "") == "Username is required"


# Practical Negative Testing with Parametrization
import pytest

@pytest.mark.parametrize("username, password", [
    ("", "admin123"),
    ("admin", ""),
    ("wronguser", "admin123"),
    ("admin", "wrong123"),
    ("", "")
])
def test_negative_login(username, password):

    result = login(username, password)

    assert result != "Login successful"
    
