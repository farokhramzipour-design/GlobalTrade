from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.trade_contract.TradeContract])
def read_trade_contracts(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve trade contracts.
    """
    if current_user.is_superuser:
        contracts = crud.trade_contract.get_multi(db, skip=skip, limit=limit)
    else:
        # For simplicity, returning contracts where user is either buyer or seller
        # In a real app, you might want separate endpoints or more complex filtering
        buyer_contracts = crud.trade_contract.get_by_buyer(db, buyer_id=current_user.id, skip=skip, limit=limit)
        seller_contracts = crud.trade_contract.get_by_seller(db, seller_id=current_user.id, skip=skip, limit=limit)
        # Merge and deduplicate if necessary (though IDs shouldn't overlap)
        contracts = list({c.id: c for c in buyer_contracts + seller_contracts}.values())
        
    return contracts

@router.post("/", response_model=schemas.trade_contract.TradeContract)
def create_trade_contract(
    *,
    db: Session = Depends(deps.get_db),
    contract_in: schemas.trade_contract.TradeContractCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new trade contract.
    """
    # Basic validation: User creating the contract should probably be involved in it
    # unless they are an admin or a broker.
    # For now, we allow creation if the user is authenticated.
    
    contract = crud.trade_contract.create(db, obj_in=contract_in)
    return contract

@router.get("/{id}", response_model=schemas.trade_contract.TradeContract)
def read_trade_contract(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get trade contract by ID.
    """
    contract = crud.trade_contract.get(db, id=id)
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
    
    # Permission check
    if not current_user.is_superuser and (contract.buyer_id != current_user.id and contract.seller_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    return contract

@router.put("/{id}", response_model=schemas.trade_contract.TradeContract)
def update_trade_contract(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    contract_in: schemas.trade_contract.TradeContractUpdate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a trade contract.
    """
    contract = crud.trade_contract.get(db, id=id)
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
        
    if not current_user.is_superuser and (contract.buyer_id != current_user.id and contract.seller_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    contract = crud.trade_contract.update(db, db_obj=contract, obj_in=contract_in)
    return contract
