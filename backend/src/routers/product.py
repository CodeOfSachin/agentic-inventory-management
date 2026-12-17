from fastapi import APIRouter

from src.models.product import ProductCreate, ProductResponse

from src.services.product import calculate_stock_value, is_low_stock

router = APIRouter()

@router.post("/products", status_code=201)
def create_product(
    product_details: ProductCreate
) -> ProductResponse:
    
    total_value = calculate_stock_value(product_details)
    low_stock = is_low_stock(product_details)

    return ProductResponse(
        product=product_details,
        total_value=total_value,
        low_stock=low_stock
    )
    