
from fastapi import FastAPI
from src.routers.product import router as product_router
from src.db.sqlite import Database
from loguru import logger
import uvicorn

app = FastAPI()

@app.on_event("startup")
async def startup():
    Database.initialize_database()
    logger.success("Application started successfully")


@app.on_event("shutdown")
async def shutdown():
    logger.info("Application shutting down")


app.include_router(product_router)

@app.get("/health")
async def root():
    return {"Health": "Server is running."}

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
