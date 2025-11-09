# schemas/product_schema.py
from pydantic import BaseModel, Field, PositiveFloat
from typing import Optional

class ProductInput(BaseModel):
    """Схема для входящих данных (создание/обновление продукта)."""
    name: str = Field(..., min_length=2, max_length=120, description="Название продукта")
    price: PositiveFloat = Field(..., description="Цена продукта должна быть > 0")
    description: Optional[str] = Field(None, max_length=500, description="Описание продукта")


class ProductOutput(BaseModel):
    """Схема для вывода (ответ API)."""
    id: int
    name: str
    price: float
    description: Optional[str] = None

    model_config = {
        "from_attributes": True  # аналог старого orm_mode=True
    }
