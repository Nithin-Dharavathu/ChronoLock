from fastapi import APIRouter, HTTPException, status

from src.auth.utils import hash_password, verify_password
from data.user_db import useroperations
from src.schema import UserDetails

userrouter = APIRouter()

@userrouter.post("/usercreate", status_code=status.HTTP_201_CREATED)
async def create_user(userdetails: UserDetails) -> dict:
    userdetails = userdetails.model_dump()
    email_check = await useroperations.user_check(userdetails["email"])
    if email_check is True:
        raise HTTPException(
            status_code=405,
            detail="user already registered with the email"
        )
    userdetails["password"] = hash_password(userdetails["password"])
    await useroperations.create_user(userdetails)
    return{
        "message" : "user created sucessfully"
    }

@userrouter.post("/userlogin", status_code=status.HTTP_200_OK)
async def user_login(email: str, password: str) -> dict:
    password_verification = await verify_password(password, email)
    if password_verification is False:
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )
    return{
        "message" : "user login successfull"
    }