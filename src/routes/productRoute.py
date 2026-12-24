from fastapi import APIRouter
from src.utils.utils import get_all_products

productroute=APIRouter()

@productroute.get("/")
def getproduct():
    return get_all_products()

@productroute.post("/create")
def createproduct():
       return []