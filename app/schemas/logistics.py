from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.logistics import TransportMode, ShipmentStatus

# --- Shipment Schemas ---
class ShipmentBase(BaseModel):
    trade_contract_id: int
    carrier_name: str
    transport_mode: TransportMode
    tracking_number: Optional[str] = None
    bill_of_lading: Optional[str] = None
    container_number: Optional[str] = None
    origin: str
    destination: str
    etd: Optional[datetime] = None
    eta: Optional[datetime] = None
    freight_cost: Optional[float] = None
    currency: Optional[str] = "USD"
    status: Optional[ShipmentStatus] = ShipmentStatus.BOOKED

class ShipmentCreate(ShipmentBase):
    pass

class ShipmentUpdate(BaseModel):
    carrier_name: Optional[str] = None
    transport_mode: Optional[TransportMode] = None
    tracking_number: Optional[str] = None
    bill_of_lading: Optional[str] = None
    container_number: Optional[str] = None
    etd: Optional[datetime] = None
    eta: Optional[datetime] = None
    status: Optional[ShipmentStatus] = None

class Shipment(ShipmentBase):
    id: int

    class Config:
        from_attributes = True

# --- Freight Rate Schemas ---
class FreightRateBase(BaseModel):
    carrier_name: str
    transport_mode: TransportMode
    origin: str
    destination: str
    rate: float
    currency: str = "USD"
    valid_until: Optional[datetime] = None

class FreightRateCreate(FreightRateBase):
    pass

class FreightRate(FreightRateBase):
    id: int

    class Config:
        from_attributes = True
