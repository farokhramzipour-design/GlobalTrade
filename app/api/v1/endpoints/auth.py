from datetime import timedelta
from typing import Any
import pyotp

from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.core import security
from app.core.config import settings
from app.crud.crud_audit import audit as audit_crud

router = APIRouter()

@router.post("/login", response_model=schemas.token.Token)
def login_access_token(
    request: Request,
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = crud.user.authenticate(
        db, email=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not crud.user.is_active(user):
        raise HTTPException(status_code=400, detail="Inactive user")
    
    # Audit Log
    client_info = deps.get_client_info(request)
    audit_crud.create(
        db, 
        user_id=user.id, 
        action="LOGIN", 
        ip_address=client_info["ip"], 
        device_info=client_info["user_agent"]
    )

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.post("/register", response_model=schemas.user.User)
def register_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: schemas.user.UserCreate,
) -> Any:
    """
    Create new user without the need to be logged in
    """
    user = crud.user.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system",
        )
    user = crud.user.create(db, obj_in=user_in)
    return user

@router.post("/mfa/setup", response_model=schemas.auth.MFASetup)
def setup_mfa(
    current_user: models.user.User = Depends(deps.get_current_active_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Generate MFA secret for the user
    """
    secret = pyotp.random_base32()
    current_user.mfa_secret = secret
    db.commit()
    
    uri = pyotp.totp.TOTP(secret).provisioning_uri(
        name=current_user.email, 
        issuer_name=settings.PROJECT_NAME
    )
    return {"secret": secret, "uri": uri}

@router.post("/mfa/verify")
def verify_mfa(
    mfa_in: schemas.auth.MFAVerify,
    current_user: models.user.User = Depends(deps.get_current_active_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Verify MFA code and enable MFA for the user
    """
    if not current_user.mfa_secret:
        raise HTTPException(status_code=400, detail="MFA not setup")
        
    totp = pyotp.TOTP(current_user.mfa_secret)
    if not totp.verify(mfa_in.code):
        raise HTTPException(status_code=400, detail="Invalid code")
        
    current_user.mfa_enabled = True
    db.commit()
    return {"message": "MFA enabled successfully"}
