from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.trade_contract import Incoterm

class TradeContractBase(BaseModel):
    buyer_id: int
    seller_id: int
    incoterm: Incoterm
    currency: str
    contract_value: float
    quantity: float
    unit_of_measure: str
    delivery_deadline: datetime
    delivery_terms: Optional[str] = None
    penalties_terms: Optional[str] = None
    sla_terms: Optional[str] = None
    status: Optional[str] = "DRAFT"

class TradeContractCreate(TradeContractBase):
    pass

class TradeContractUpdate(BaseModel):
    incoterm: Optional[Incoterm] = None
    currency: Optional[str] = None
    contract_value: Optional[float] = None
    quantity: Optional[float] = None
    delivery_deadline: Optional[datetime] = None
    delivery_terms: Optional[str] = None
    penalties_terms: Optional[str] = None
    sla_terms: Optional[str] = None
    status: Optional[str] = None

class TradeContract(TradeContractBase):
    id: int

    class Config:
        from_attributes = True
