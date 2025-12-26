from typing import List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.logistics import Shipment, FreightRate
from app.schemas.logistics import ShipmentCreate, ShipmentUpdate, FreightRateCreate

class CRUDShipment(CRUDBase[Shipment, ShipmentCreate, ShipmentUpdate]):
    def get_by_contract(self, db: Session, *, contract_id: int) -> List[Shipment]:
        return db.query(self.model).filter(Shipment.trade_contract_id == contract_id).all()
    
    def get_by_tracking(self, db: Session, *, tracking_number: str) -> Optional[Shipment]:
        return db.query(self.model).filter(Shipment.tracking_number == tracking_number).first()

class CRUDFreightRate(CRUDBase[FreightRate, FreightRateCreate, FreightRateCreate]): # Using Create schema for update as well for simplicity
    def get_rates(self, db: Session, *, origin: str, destination: str) -> List[FreightRate]:
        return db.query(self.model).filter(
            FreightRate.origin == origin, 
            FreightRate.destination == destination
        ).all()

shipment = CRUDShipment(Shipment)
freight_rate = CRUDFreightRate(FreightRate)
