import os
import jwt

from uuid import uuid4
from passlib.context import CryptContext
from data.user_db import useroperations
from datetime import datetime, timedelta

access_token_expiry = 3600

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


def create_token_jwt(userdata: dict, expiry: timedelta = None, refresh: bool = False):
    payload = {}

    payload["user"] = userdata
    payload["exp"] = datetime.now() + (expiry if expiry is not None else timedelta(seconds=access_token_expiry))
    payload["jti"] = str(uuid4())
    payload["refresh"] = refresh

    token = jwt.encode(
        payload= payload,
        key= os.getenv("jwt_token"),
        algorithm= os.getenv("jwt_algorithm")
    )

    return token


def decode_token_jwt(token: str) -> dict:
    decode = jwt.decode(
        jwt=token,
        key= os.getenv("jwt_token"),
        algorithms= [os.getenv("jwt_algorithm")]
    )
    return decode