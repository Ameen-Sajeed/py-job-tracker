from pydantic import BaseModel, Field
from typing import Literal

class JobApplication(BaseModel):
    company:str = Field(min_length=2),
    position:str
    location:str
    salary:float = Field(gt=0),
    
    status:Literal["applied", "interviewing", "offered", "rejected"] = "applied"
    