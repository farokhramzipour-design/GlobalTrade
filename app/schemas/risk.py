from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.risk import RiskLevel, ClaimStatus

# --- Risk Profile ---
class RiskProfileBase(BaseModel):
    user_id: Optional[int] = None
    country_code: Optional[str] = None
    risk_score: int
    risk_level: RiskLevel
    details: Optional[str] = None

class RiskProfileCreate(RiskProfileBase):
    pass

class RiskProfile(RiskProfileBase):
    id: int
    last_updated: datetime

    class Config:
        from_attributes = True

# --- Insurance Policy ---
class InsurancePolicyBase(BaseModel):
    shipment_id: int
    provider: str
    policy_number: str
    coverage_amount: float
    premium: float
    currency: str = "USD"
    start_date: datetime
    end_date: datetime
    status: Optional[str] = "ACTIVE"

class InsurancePolicyCreate(InsurancePolicyBase):
    pass

class InsurancePolicy(InsurancePolicyBase):
    id: int

    class Config:
        from_attributes = True

# --- Insurance Claim ---
class InsuranceClaimBase(BaseModel):
    policy_id: int
    claim_amount: float
    description: str

class InsuranceClaimCreate(InsuranceClaimBase):
    pass

class InsuranceClaim(InsuranceClaimBase):
    id: int
    status: ClaimStatus
    filed_at: datetime
    resolution_date: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- Fraud Alert ---
class FraudAlertBase(BaseModel):
    target_type: str
    target_id: int
    severity: RiskLevel
    reason: str

class FraudAlertCreate(FraudAlertBase):
    pass

class FraudAlert(FraudAlertBase):
    id: int
    detected_at: datetime
    is_resolved: bool

    class Config:
        from_attributes = True
