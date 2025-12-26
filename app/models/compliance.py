from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import enum

class DeclarationType(str, enum.Enum):
    IMPORT = "IMPORT"
    EXPORT = "EXPORT"

class DeclarationStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    UNDER_REVIEW = "UNDER_REVIEW"
    CLEARED = "CLEARED"
    REJECTED = "REJECTED"

class DocumentType(str, enum.Enum):
    COMMERCIAL_INVOICE = "COMMERCIAL_INVOICE"
    PACKING_LIST = "PACKING_LIST"
    CERTIFICATE_OF_ORIGIN = "CERTIFICATE_OF_ORIGIN"
    INSURANCE_CERTIFICATE = "INSURANCE_CERTIFICATE"
    OTHER = "OTHER"

class CustomsDeclaration(Base):
    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, ForeignKey("shipment.id"), nullable=False)
    
    declaration_number = Column(String, index=True, unique=True, nullable=True)
    type = Column(Enum(DeclarationType), nullable=False)
    status = Column(Enum(DeclarationStatus), default=DeclarationStatus.DRAFT)
    
    submission_date = Column(DateTime(timezone=True), nullable=True)
    clearance_date = Column(DateTime(timezone=True), nullable=True)
    
    remarks = Column(String, nullable=True)
    
    shipment = relationship("Shipment")

class TradeDocument(Base):
    id = Column(Integer, primary_key=True, index=True)
    trade_contract_id = Column(Integer, ForeignKey("tradecontract.id"), nullable=False)
    
    document_type = Column(Enum(DocumentType), nullable=False)
    file_url = Column(String, nullable=False) # In a real app, this points to S3/Blob storage
    
    is_verified = Column(Boolean, default=False)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    trade_contract = relationship("TradeContract")

class ComplianceCheck(Base):
    id = Column(Integer, primary_key=True, index=True)
    entity_name = Column(String, index=True)
    country_code = Column(String, index=True)
    check_date = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String) # PASSED, FAILED, FLAGGED
    details = Column(String, nullable=True)
