from pydantic import BaseModel

class Orders(BaseModel): 
  name: str
  category:str
  price:float
  quantity:int
  inStock: bool