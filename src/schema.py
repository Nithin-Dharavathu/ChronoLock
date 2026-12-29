from pydantic import BaseModel, Field
from typing import Optional

class ServiceClass(BaseModel):
    name : str = Field(description="Name of the service provided")
    price : int = Field(description="Price of the service charged")
    staff : Optional[str] = Field(description="Staff assigned to the service", default=None)
    description : Optional[str] = Field(description="datiled description of the service")
    experience : Optional[str] = Field(description="experience has in the service")

class UpdateService(BaseModel):
    name: Optional[str] = Field(default=None, description="Name of the service provided")
    price: Optional[int] = Field(default=None, description="Price of the service charged")
    staff: Optional[str] = Field(default=None, description="Staff assigned to the service")
    description: Optional[str] = Field(default=None, description="Detailed description of the service")
    experience: Optional[str] = Field(default=None, description="Experience in the service")

class UserDetails(BaseModel):
    name: str = Field(description="Name of the user")
    first_name: Optional[str] = Field(description="first name of the user")
    last_name: Optional[str] = Field(description="second name of the user")
    password: str = Field(max_length=12, min_length=5, description="password for the user login")
    email: str = Field(description="email id of the user")

class UserLogin(BaseModel):
    email: str = Field(description="email address of the user email")
    password: str = Field(description="password of the application setup by user")