from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.finance import PaymentMethod, PaymentStatus

# --- Payment ---
class PaymentBase(BaseModel):
    trade_contract_id: int
    payer_id: int
    payee_id: int
    amount: float
    currency: str = "USD"
    payment_method: PaymentMethod
    status: Optional[PaymentStatus] = PaymentStatus.PENDING
    transaction_reference: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    status: Optional[PaymentStatus] = None
    transaction_reference: Optional[str] = None
    processed_at: Optional[datetime] = None

class Payment(PaymentBase):
    id: int
    created_at: datetime
    processed_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- Wallet ---
class WalletBase(BaseModel):
    user_id: int
    balance: float
    currency: str = "USD"

class Wallet(WalletBase):
    id: int

    class Config:
        from_attributes = True

# --- Letter of Credit ---
class LetterOfCreditBase(BaseModel):
    trade_contract_id: int
    issuing_bank: str
    applicant_id: int
    beneficiary_id: int
    amount: float
    currency: str
    expiry_date: datetime
    status: Optional[str] = "ISSUED"

class LetterOfCreditCreate(LetterOfCreditBase):
    pass

class LetterOfCredit(LetterOfCreditBase):
    id: int

    class Config:
        from_attributes = True
