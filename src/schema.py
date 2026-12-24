from pydantic import BaseModel, Field
from typing import Optional

class ServiceClass(BaseModel):
    # id: int = Field(description="id number of the service")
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