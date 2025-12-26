from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import enum

class PaymentMethod(str, enum.Enum):
    LETTER_OF_CREDIT = "LETTER_OF_CREDIT"
    OPEN_ACCOUNT = "OPEN_ACCOUNT"
    ESCROW = "ESCROW"
    ADVANCE_PAYMENT = "ADVANCE_PAYMENT"
    DEFERRED_PAYMENT = "DEFERRED_PAYMENT"
    WIRE_TRANSFER = "WIRE_TRANSFER"

class PaymentStatus(str, enum.Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

class Payment(Base):
    id = Column(Integer, primary_key=True, index=True)
    trade_contract_id = Column(Integer, ForeignKey("tradecontract.id"), nullable=False)
    payer_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    payee_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    
    amount = Column(Float, nullable=False)
    currency = Column(String, default="USD")
    payment_method = Column(Enum(PaymentMethod), nullable=False)
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)
    
    transaction_reference = Column(String, unique=True, index=True, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True), nullable=True)

    trade_contract = relationship("TradeContract")
    payer = relationship("User", foreign_keys=[payer_id])
    payee = relationship("User", foreign_keys=[payee_id])

class Wallet(Base):
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id"), unique=True, nullable=False)
    balance = Column(Float, default=0.0)
    currency = Column(String, default="USD")
    
    user = relationship("User")

class LetterOfCredit(Base):
    id = Column(Integer, primary_key=True, index=True)
    trade_contract_id = Column(Integer, ForeignKey("tradecontract.id"), nullable=False)
    issuing_bank = Column(String, nullable=False)
    
    # Usually Buyer is Applicant, Seller is Beneficiary
    applicant_id = Column(Integer, ForeignKey("user.id"), nullable=False) 
    beneficiary_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    
    amount = Column(Float, nullable=False)
    currency = Column(String, nullable=False)
    expiry_date = Column(DateTime, nullable=False)
    
    status = Column(String, default="ISSUED") # ISSUED, PRESENTED, HONORED, EXPIRED
    
    trade_contract = relationship("TradeContract")
