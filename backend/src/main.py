from fastapi import FastAPI
from src.routers.product import router as product_router
import uvicorn

app = FastAPI()

app.include_router(product_router)

@app.get("/health")
async def root():
    return {"Health": "Server is running."}

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)