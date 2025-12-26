from typing import List
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.trade_contract import TradeContract
from app.schemas.trade_contract import TradeContractCreate, TradeContractUpdate

class CRUDTradeContract(CRUDBase[TradeContract, TradeContractCreate, TradeContractUpdate]):
    def get_by_buyer(self, db: Session, *, buyer_id: int, skip: int = 0, limit: int = 100) -> List[TradeContract]:
        return db.query(self.model).filter(TradeContract.buyer_id == buyer_id).offset(skip).limit(limit).all()

    def get_by_seller(self, db: Session, *, seller_id: int, skip: int = 0, limit: int = 100) -> List[TradeContract]:
        return db.query(self.model).filter(TradeContract.seller_id == seller_id).offset(skip).limit(limit).all()

trade_contract = CRUDTradeContract(TradeContract)
