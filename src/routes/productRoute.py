from fastapi import APIRouter,HTTPException
from src.utils.utils import get_all_products
from src.dtos.productSchema import CreateProduct

productRoutes=APIRouter()

@productRoutes.get("/")
def getAllProducts(product_id: int | None = None):
    allProducts = get_all_products()
    if not product_id:
        return allProducts

    for product in allProducts:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=400, detail={"error": "Product not found for this ID."}
    )


@productRoutes.get("/{id}")
def getOneProduct(id: int):
    pass


@productRoutes.post("/create")
def createProduct(product:CreateProduct):
    return product
