from pydantic import BaseModel; 
from typing import Optional


class Admin(BaseModel): 
  name:str
  email:str
  password: str
  age : Optional[str] = 30
  isadmin:Optional[bool] = False