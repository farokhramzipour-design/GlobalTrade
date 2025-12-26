from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import enum

class RiskLevel(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class ClaimStatus(str, enum.Enum):
    FILED = "FILED"
    UNDER_REVIEW = "UNDER_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PAID = "PAID"

class RiskProfile(Base):
    id = Column(Integer, primary_key=True, index=True)
    # Can be linked to a User (Counterparty) or just a Country code
    user_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    country_code = Column(String, index=True, nullable=True)
    
    risk_score = Column(Integer, nullable=False) # 0-100
    risk_level = Column(Enum(RiskLevel), default=RiskLevel.LOW)
    last_updated = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    details = Column(Text, nullable=True)
    
    user = relationship("User")

class InsurancePolicy(Base):
    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, ForeignKey("shipment.id"), nullable=False)
    
    provider = Column(String, nullable=False)
    policy_number = Column(String, unique=True, index=True, nullable=False)
    coverage_amount = Column(Float, nullable=False)
    premium = Column(Float, nullable=False)
    currency = Column(String, default="USD")
    
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    status = Column(String, default="ACTIVE")
    
    shipment = relationship("Shipment")

class InsuranceClaim(Base):
    id = Column(Integer, primary_key=True, index=True)
    policy_id = Column(Integer, ForeignKey("insurancepolicy.id"), nullable=False)
    
    claim_amount = Column(Float, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(Enum(ClaimStatus), default=ClaimStatus.FILED)
    filed_at = Column(DateTime(timezone=True), server_default=func.now())
    resolution_date = Column(DateTime(timezone=True), nullable=True)
    
    policy = relationship("InsurancePolicy")

class FraudAlert(Base):
    id = Column(Integer, primary_key=True, index=True)
    target_type = Column(String, nullable=False) # e.g., "PAYMENT", "USER", "SHIPMENT"
    target_id = Column(Integer, nullable=False)
    
    severity = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM)
    reason = Column(String, nullable=False)
    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    is_resolved = Column(Integer, default=0) # 0 or 1 (Boolean)
