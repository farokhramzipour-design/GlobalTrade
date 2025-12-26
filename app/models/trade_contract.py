from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import enum

class Incoterm(str, enum.Enum):
    EXW = "EXW"
    FCA = "FCA"
    CPT = "CPT"
    CIP = "CIP"
    DAP = "DAP"
    DPU = "DPU"
    DDP = "DDP"
    FAS = "FAS"
    FOB = "FOB"
    CFR = "CFR"
    CIF = "CIF"

class TradeContract(Base):
    id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    seller_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    
    incoterm = Column(Enum(Incoterm), nullable=False)
    currency = Column(String, nullable=False) # e.g., USD, EUR
    contract_value = Column(Float, nullable=False)
    
    quantity = Column(Float, nullable=False)
    unit_of_measure = Column(String, nullable=False) # e.g., kg, units, tons
    
    delivery_deadline = Column(DateTime, nullable=False)
    delivery_terms = Column(Text, nullable=True)
    
    penalties_terms = Column(Text, nullable=True)
    sla_terms = Column(Text, nullable=True)
    
    status = Column(String, default="DRAFT") # DRAFT, ACTIVE, COMPLETED, CANCELLED

    buyer = relationship("User", foreign_keys=[buyer_id])
    seller = relationship("User", foreign_keys=[seller_id])
