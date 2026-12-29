from fastapi import APIRouter, HTTPException, status

from data.user_db import useroperations
from src.schema import UserDetails

userrouter = APIRouter()

@userrouter.post("/usercreate", status_code=status.HTTP_201_CREATED)
async def create_user(userdetails: UserDetails) -> dict:
    new_user = await useroperations.create_user(userdetails)
    return{
        "message" : "user created sucessfully"
    }

@userrouter.post("/userlogin", status_code=status.HTTP_200_OK)
async def user_login(email: str, password: str) -> dict:
    result = await useroperations.get_user_details(email, password)
    if result is None:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )
    return{
        "message" : "user login successfull"
    }