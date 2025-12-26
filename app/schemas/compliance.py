from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.compliance import DeclarationType, DeclarationStatus, DocumentType

# --- Customs Declaration ---
class CustomsDeclarationBase(BaseModel):
    shipment_id: int
    type: DeclarationType
    declaration_number: Optional[str] = None
    status: Optional[DeclarationStatus] = DeclarationStatus.DRAFT
    remarks: Optional[str] = None

class CustomsDeclarationCreate(CustomsDeclarationBase):
    pass

class CustomsDeclarationUpdate(BaseModel):
    declaration_number: Optional[str] = None
    status: Optional[DeclarationStatus] = None
    submission_date: Optional[datetime] = None
    clearance_date: Optional[datetime] = None
    remarks: Optional[str] = None

class CustomsDeclaration(CustomsDeclarationBase):
    id: int
    submission_date: Optional[datetime] = None
    clearance_date: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- Trade Document ---
class TradeDocumentBase(BaseModel):
    trade_contract_id: int
    document_type: DocumentType
    file_url: str

class TradeDocumentCreate(TradeDocumentBase):
    pass

class TradeDocument(TradeDocumentBase):
    id: int
    is_verified: bool
    uploaded_at: datetime

    class Config:
        from_attributes = True

# --- Compliance Check ---
class ComplianceCheckBase(BaseModel):
    entity_name: str
    country_code: str

class ComplianceCheckCreate(ComplianceCheckBase):
    pass

class ComplianceCheck(ComplianceCheckBase):
    id: int
    check_date: datetime
    status: str
    details: Optional[str] = None

    class Config:
        from_attributes = True
