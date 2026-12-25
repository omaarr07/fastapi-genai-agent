from fastapi import APIRouter
from src.utils.utils import get_all_products

productroute=APIRouter()

@productroute.get("/")
def getproduct():
    return get_all_products()

@productroute.get("/{id}")
def getOneProduct(id:int):
      
      allproducts=get_all_products()
      for product in allproducts:
            if product["id"]==id:
                  return product    
            return {"product":"Product Not Found"}
                  
      

@productroute.post("/create")
def createproduct():
       return []