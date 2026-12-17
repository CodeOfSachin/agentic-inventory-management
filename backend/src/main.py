from fastapi import FastAPI
from src.routers.product import router as product_router

app = FastAPI()

app.include_router(product_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}