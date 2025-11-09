from pydantic import BaseModel
from schemas.product_schema import ProductOutput

class CartItemOutput(BaseModel):
    product: ProductOutput
    quantity: int

    model_config = {"from_attributes": True}  # чтобы работать с ORM

class CartItemInput(BaseModel):
    product_id: int
    quantity: int = 1
