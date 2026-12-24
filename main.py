from fastapi import FastAPI
from src.routes.productRoute import productroute

app=FastAPI(

    title="FastAPi Crash Course",
    description="We are going to learn all the important topics "
)
@app.get("/")
def home():
    return {
        "message":"This is an example"
    }


app.include_router(productroute,prefix="/product")