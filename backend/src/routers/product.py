from fastapi import APIRouter
from src.models.product import ProductCreate

router = APIRouter()

@router.post("/products", status_code=201)
def create_product(
    product_details: ProductCreate
):
    return product_details
    