from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import enum

class TransportMode(str, enum.Enum):
    SEA = "SEA"
    AIR = "AIR"
    ROAD = "ROAD"
    RAIL = "RAIL"

class ShipmentStatus(str, enum.Enum):
    BOOKED = "BOOKED"
    IN_TRANSIT = "IN_TRANSIT"
    ARRIVED_AT_PORT = "ARRIVED_AT_PORT"
    CUSTOMS_CLEARANCE = "CUSTOMS_CLEARANCE"
    DELIVERED = "DELIVERED"
    DELAYED = "DELAYED"

class Shipment(Base):
    id = Column(Integer, primary_key=True, index=True)
    trade_contract_id = Column(Integer, ForeignKey("tradecontract.id"), nullable=False)
    
    carrier_name = Column(String, nullable=False)
    transport_mode = Column(Enum(TransportMode), nullable=False)
    
    tracking_number = Column(String, index=True, unique=True, nullable=True)
    bill_of_lading = Column(String, index=True, unique=True, nullable=True)
    container_number = Column(String, index=True, nullable=True)
    
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    
    etd = Column(DateTime, nullable=True) # Estimated Time of Departure
    eta = Column(DateTime, nullable=True) # Estimated Time of Arrival
    
    freight_cost = Column(Float, nullable=True)
    currency = Column(String, default="USD")
    
    status = Column(Enum(ShipmentStatus), default=ShipmentStatus.BOOKED)
    
    trade_contract = relationship("TradeContract")

class FreightRate(Base):
    id = Column(Integer, primary_key=True, index=True)
    carrier_name = Column(String, nullable=False)
    transport_mode = Column(Enum(TransportMode), nullable=False)
    origin = Column(String, index=True, nullable=False)
    destination = Column(String, index=True, nullable=False)
    rate = Column(Float, nullable=False)
    currency = Column(String, default="USD")
    valid_until = Column(DateTime, nullable=True)
