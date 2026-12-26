from pydantic import BaseModel

class CreateProduct(BaseModel):
    name:str
    price:int
    category:str
    stock:int

class UpdateProduct(BaseModel):
        name:str=None
        price:int=None
        category:str=None
        stock:int=None
        

