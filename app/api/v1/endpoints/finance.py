from typing import Any, List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.models.finance import PaymentStatus

router = APIRouter()

# --- Payments ---

@router.post("/payments", response_model=schemas.finance.Payment)
def create_payment(
    *,
    db: Session = Depends(deps.get_db),
    payment_in: schemas.finance.PaymentCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Initiate a payment.
    """
    # Verify contract exists
    contract = crud.trade_contract.get(db, id=payment_in.trade_contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Trade Contract not found")
        
    payment = crud.finance.payment.create(db, obj_in=payment_in)
    return payment

@router.get("/payments/contract/{contract_id}", response_model=List[schemas.finance.Payment])
def read_payments_by_contract(
    *,
    db: Session = Depends(deps.get_db),
    contract_id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    List payments for a contract.
    """
    payments = crud.finance.payment.get_by_contract(db, contract_id=contract_id)
    return payments

@router.put("/payments/{id}/status", response_model=schemas.finance.Payment)
def update_payment_status(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    status: PaymentStatus,
    transaction_reference: str = None,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update payment status (e.g., COMPLETED).
    """
    payment = crud.finance.payment.get(db, id=id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    update_data = {"status": status}
    if status == PaymentStatus.COMPLETED:
        update_data["processed_at"] = datetime.utcnow()
    if transaction_reference:
        update_data["transaction_reference"] = transaction_reference
        
    payment = crud.finance.payment.update(db, db_obj=payment, obj_in=update_data)
    
    # If completed, update wallets (simplified logic)
    if status == PaymentStatus.COMPLETED:
        payer_wallet = crud.finance.wallet.get_by_user(db, user_id=payment.payer_id)
        payee_wallet = crud.finance.wallet.get_by_user(db, user_id=payment.payee_id)
        
        if payer_wallet and payee_wallet:
            # In a real app, use a transaction block to ensure atomicity
            payer_wallet.balance -= payment.amount
            payee_wallet.balance += payment.amount
            db.commit()
            
    return payment

# --- Wallets ---

@router.get("/wallets/me", response_model=schemas.finance.Wallet)
def read_my_wallet(
    db: Session = Depends(deps.get_db),
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user's wallet.
    """
    wallet = crud.finance.wallet.get_by_user(db, user_id=current_user.id)
    if not wallet:
        # Create one if it doesn't exist
        wallet = models.finance.Wallet(user_id=current_user.id, balance=0.0)
        db.add(wallet)
        db.commit()
        db.refresh(wallet)
    return wallet

# --- Letters of Credit ---

@router.post("/letters-of-credit", response_model=schemas.finance.LetterOfCredit)
def create_lc(
    *,
    db: Session = Depends(deps.get_db),
    lc_in: schemas.finance.LetterOfCreditCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Issue a Letter of Credit.
    """
    lc = crud.finance.letter_of_credit.create(db, obj_in=lc_in)
    return lc
