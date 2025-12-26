from typing import Optional
from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    hs_code: str
    country_of_origin: str
    unit_price: float
    description: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    hs_code: Optional[str] = None
    country_of_origin: Optional[str] = None
    unit_price: Optional[float] = None
    description: Optional[str] = None

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True
