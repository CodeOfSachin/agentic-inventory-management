from pydantic import BaseModel, Field
from decimal import Decimal

class ProductCreate(BaseModel):
    name: str = Field(min_length=2)
    sku: str = Field(min_length=3)    # Stock keeping Unit
    quantity: int = Field(ge=0)       # Greater Than or equal to
    price: Decimal = Field(gt=0, max_digits=7, decimal_places=2)        # Greater than 
    description: str | None = None

class ProductResponse(BaseModel):
    product: ProductCreate
    total_value: Decimal = Field(ge=0, decimal_places=2)
    low_stock: bool