from pydantic import BaseModel, Field
from typing import Optional

class Service(BaseModel):
    id: int = Field(description="id number of the service")
    name : str = Field(description="Name of the service provided")
    price : int = Field(description="Price of the service charged")
    staff : Optional[str] = Field(description="Staff assigned to the service", default=None)
    description : Optional[str] = Field(description="datiled description of the service")
    exeprience : Optional[str] = Field(description="experience has in the service")

