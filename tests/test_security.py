from passlib.context import CryptContext


def test_bcrypt_backend_hashes_and_verifies_password():
    context = CryptContext(schemes=["bcrypt"])
    password = "x" * 72

    hashed_password = context.hash(password)

    assert context.verify(password, hashed_password)
