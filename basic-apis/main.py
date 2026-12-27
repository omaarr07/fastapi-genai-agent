from fastapi import FastAPI
from src.routes.productRoute import productRoutes
from src.routes.userRoute import userRoute

app=FastAPI(

    title="FastAPi Crash Course",
    description="We are going to learn all the important topics "
)
@app.get("/")
def home():
    return {
        "message":"This is an example"
    }


app.include_router(productRoutes,prefix="/product")#
app.include_router(userRoute,prefix="/users")