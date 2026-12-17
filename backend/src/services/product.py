from decimal import Decimal
from src.models.product import ProductCreate


def calculate_stock_value(product: ProductCreate) -> Decimal:
    return product.quantity * product.price

def is_low_stock(product: ProductCreate) -> bool:
    return product.quantity <= 5
