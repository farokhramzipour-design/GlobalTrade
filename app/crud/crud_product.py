from typing import Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    def get_by_hs_code(self, db: Session, *, hs_code: str) -> Optional[Product]:
        return db.query(self.model).filter(Product.hs_code == hs_code).first()

product = CRUDProduct(Product)
