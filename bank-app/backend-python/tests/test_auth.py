from utils.crypto import hash_password

# Тестовые данные, в production не попадают
TEST_USER = "test.user@demo-bank.example"
TEST_PASSWORD = "test-password"


def test_hash_is_stable():
    assert hash_password(TEST_PASSWORD) == hash_password(TEST_PASSWORD)


def test_hash_differs():
    assert hash_password("a") != hash_password("b")
