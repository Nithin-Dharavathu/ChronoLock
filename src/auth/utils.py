from passlib.context import CryptContext
from data.user_db import useroperations

password_hash = CryptContext(
    schemes=["bcrypt"],
    deprecated = "auto"
)

def hash_password(password: str) -> str:
    hashed_password = password_hash.hash(password)
    return hashed_password

async def verify_password(password: str, gmail: str) -> bool:

    hashed_password = await useroperations.get_hashed_password(gmail)

    print("Retrieved password type:", type(hashed_password))
    print("Retrieved hash:", repr(hashed_password))

    if hashed_password is None:
        return False

    print("Verification:", password_hash.verify(password, hashed_password))

    return password_hash.verify(password, hashed_password)