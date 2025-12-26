from typing import List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.risk import RiskProfile, InsurancePolicy, InsuranceClaim, FraudAlert
from app.schemas.risk import RiskProfileCreate, InsurancePolicyCreate, InsuranceClaimCreate, FraudAlertCreate

class CRUDRiskProfile(CRUDBase[RiskProfile, RiskProfileCreate, RiskProfileCreate]):
    def get_by_user(self, db: Session, *, user_id: int) -> Optional[RiskProfile]:
        return db.query(self.model).filter(RiskProfile.user_id == user_id).first()
    
    def get_by_country(self, db: Session, *, country_code: str) -> Optional[RiskProfile]:
        return db.query(self.model).filter(RiskProfile.country_code == country_code).first()

class CRUDInsurancePolicy(CRUDBase[InsurancePolicy, InsurancePolicyCreate, InsurancePolicyCreate]):
    def get_by_shipment(self, db: Session, *, shipment_id: int) -> Optional[InsurancePolicy]:
        return db.query(self.model).filter(InsurancePolicy.shipment_id == shipment_id).first()

class CRUDInsuranceClaim(CRUDBase[InsuranceClaim, InsuranceClaimCreate, InsuranceClaimCreate]):
    def get_by_policy(self, db: Session, *, policy_id: int) -> List[InsuranceClaim]:
        return db.query(self.model).filter(InsuranceClaim.policy_id == policy_id).all()

class CRUDFraudAlert(CRUDBase[FraudAlert, FraudAlertCreate, FraudAlertCreate]):
    def get_unresolved(self, db: Session) -> List[FraudAlert]:
        return db.query(self.model).filter(FraudAlert.is_resolved == 0).all()

risk_profile = CRUDRiskProfile(RiskProfile)
insurance_policy = CRUDInsurancePolicy(InsurancePolicy)
insurance_claim = CRUDInsuranceClaim(InsuranceClaim)
fraud_alert = CRUDFraudAlert(FraudAlert)
