from pydantic import BaseModel,EmailStr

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

class OrderSchema(BaseModel):
      count:int=None
      product_id:int=None
      email:EmailStr=None


class UserResponse(BaseModel):
      name:str
      email:EmailStr
        

