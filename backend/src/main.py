from contextlib import asynccontextmanager

from fastapi import FastAPI
from src.routers.product import router as product_router
from src.db.sqlite import Database
from loguru import logger
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting application...")

    Database.initialize_database()

    logger.success("Database initialized successfully")
    logger.success("Application started successfully")

    yield

    # Shutdown
    logger.info("Application shutting down...")

app = FastAPI(lifespan=lifespan)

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
