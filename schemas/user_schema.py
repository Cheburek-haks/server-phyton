# schemas/user_schema.py
from pydantic import BaseModel, EmailStr, Field
from typing import List
from .cart_item_schema import CartItemOutput

class UserOutput(BaseModel):
    id: int
    username: str
    email: EmailStr
    cart_items: List[CartItemOutput] = []

    model_config = {"from_attributes": True}

class UserInput(BaseModel):
    username: str = Field(..., min_length=3, max_length=80)
    email: EmailStr
