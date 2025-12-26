from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

# --- Risk Profiles ---

@router.get("/profiles/user/{user_id}", response_model=schemas.risk.RiskProfile)
def read_user_risk_profile(
    *,
    db: Session = Depends(deps.get_db),
    user_id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get risk profile for a user (counterparty).
    """
    profile = crud.risk.risk_profile.get_by_user(db, user_id=user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Risk profile not found")
    return profile

@router.post("/profiles", response_model=schemas.risk.RiskProfile)
def create_risk_profile(
    *,
    db: Session = Depends(deps.get_db),
    profile_in: schemas.risk.RiskProfileCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create/Update a risk profile (Admin only).
    """
    # In real app, check permissions
    profile = crud.risk.risk_profile.create(db, obj_in=profile_in)
    return profile

# --- Insurance ---

@router.post("/insurance/policies", response_model=schemas.risk.InsurancePolicy)
def create_insurance_policy(
    *,
    db: Session = Depends(deps.get_db),
    policy_in: schemas.risk.InsurancePolicyCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create an insurance policy for a shipment.
    """
    policy = crud.risk.insurance_policy.create(db, obj_in=policy_in)
    return policy

@router.post("/insurance/claims", response_model=schemas.risk.InsuranceClaim)
def file_insurance_claim(
    *,
    db: Session = Depends(deps.get_db),
    claim_in: schemas.risk.InsuranceClaimCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    File an insurance claim.
    """
    claim = crud.risk.insurance_claim.create(db, obj_in=claim_in)
    return claim

# --- Fraud Detection ---

@router.get("/fraud-alerts", response_model=List[schemas.risk.FraudAlert])
def read_fraud_alerts(
    db: Session = Depends(deps.get_db),
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get unresolved fraud alerts (Admin/Compliance Officer).
    """
    alerts = crud.risk.fraud_alert.get_unresolved(db)
    return alerts
