from fastapi import APIRouter,HTTPException,BackgroundTasks
from src.utils.utils import get_all_products,create_product,simple_send
from src.dtos.productSchema import UpdateProduct,CreateProduct,OrderSchema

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

@productRoutes.put("/update/{id}")
def updateProduct(product:UpdateProduct,id:int=None):
    if not id:
        raise HTTPException(staus_code=400,detail={"error":"product ID required"})

  
    allProducts=get_all_products()
    for index, p in enumerate(allProducts):
        if p["id"]== id:
            changes={}
            for k,v in product.model_dump().items():
                if v is not None:
                    changes[k]=v
            allProducts[index]={"id":id, **p,**changes}
            create_product(allProducts)
            return {"message ": " Product is Updated Successfully"}
    raise HTTPException(status_code=400,detail={"error":"product id not found"})


@productRoutes.delete("/delete/{id}")
def deleteProduct(id:int=None):
    if not id:
            raise HTTPException(staus_code=400,detail={"error":"product ID required"})
    
      
    allProducts =get_all_products()
    for index, p in enumerate(allProducts):
            if p["id"]== id:
                allProducts.pop(index)
                create_product(allProducts)
                return {"message ": " Product is Deleted Successfully"}
    raise HTTPException(status_code=400,detail={"error":"product id not found"})

@productRoutes.post("/order")
async def getOrder(orderDetails:OrderSchema,bgTask:BackgroundTasks):

     count=orderDetails.count
     product_id=orderDetails.product_id
     email=orderDetails.email


     oneProduct=None
     allProducts=get_all_products()
     for index ,p in enumerate(allProducts):
          if p["id"]==product_id:
            oneProduct=p
            break

     if not oneProduct:
          raise HTTPException(status_code=400,detail={"error":"Product ID not found"})

     if oneProduct["stock"]<count:
          raise HTTPException(status_code=400,detail={"error":"Product Is Out Of Stock"})


     
     
     bgTask.add_task(simple_send,email)
          




     return{"message":"Order Placed Successfully"}