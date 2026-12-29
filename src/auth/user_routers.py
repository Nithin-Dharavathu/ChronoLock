from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from datetime import timedelta

from src.auth.utils import hash_password, verify_password, create_token_jwt
from data.user_db import useroperations
from src.schema import UserDetails, UserLogin

userrouter = APIRouter()

refresh_expiry = 2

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
async def user_login(userdata: UserLogin) -> dict:
    password = userdata.password
    email = userdata.email

    user_details = await useroperations.get_user_details(email)
    if user_details is not None:
        password_verification = await verify_password(password, email)
        if password_verification is True:
            acess_token = create_token_jwt(
                userdata={
                    "email" : user_details["email"],
                })
            refresh_token = create_token_jwt(
                userdata={
                    "email" : user_details["email"]
                },
                refresh=True,
                expiry=timedelta(days=refresh_expiry)
            )

            return JSONResponse(
                content={
                    "message" : "Login successfull",
                    "access_token" : acess_token,
                    "refresh_token" : refresh_token
                }
            )

    raise HTTPException(
        status_code=401,
        detail="invalid email or password"
    )