from fastapi import APIRouter,HTTPException
from src.utils.utils import get_all_products,create_product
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

    products=get_all_products()

    product=product.model_dump()

    next_id=max(p["id"]for p in products)+1
    product["id"]=next_id
    products.append(product)
    create_product(products)
    return {"message":"New Product Created Successfully"}

@productRoutes.put("/update")
def updateProduct():
    return {"message ": " Product is Updated Successfully"}
