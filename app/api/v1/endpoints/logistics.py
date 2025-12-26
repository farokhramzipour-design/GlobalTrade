from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

# --- Shipment Endpoints ---

@router.get("/shipments", response_model=List[schemas.logistics.Shipment])
def read_shipments(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve shipments.
    """
    shipments = crud.logistics.shipment.get_multi(db, skip=skip, limit=limit)
    return shipments

@router.post("/shipments", response_model=schemas.logistics.Shipment)
def create_shipment(
    *,
    db: Session = Depends(deps.get_db),
    shipment_in: schemas.logistics.ShipmentCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new shipment booking.
    """
    # Verify contract exists
    contract = crud.trade_contract.get(db, id=shipment_in.trade_contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Trade Contract not found")
        
    shipment = crud.logistics.shipment.create(db, obj_in=shipment_in)
    return shipment

@router.get("/shipments/{id}", response_model=schemas.logistics.Shipment)
def read_shipment(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get shipment by ID.
    """
    shipment = crud.logistics.shipment.get(db, id=id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment

@router.put("/shipments/{id}", response_model=schemas.logistics.Shipment)
def update_shipment(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    shipment_in: schemas.logistics.ShipmentUpdate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update shipment status or details.
    """
    shipment = crud.logistics.shipment.get(db, id=id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    shipment = crud.logistics.shipment.update(db, db_obj=shipment, obj_in=shipment_in)
    return shipment

@router.get("/shipments/track/{tracking_number}", response_model=schemas.logistics.Shipment)
def track_shipment(
    *,
    db: Session = Depends(deps.get_db),
    tracking_number: str,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Track shipment by tracking number.
    """
    shipment = crud.logistics.shipment.get_by_tracking(db, tracking_number=tracking_number)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment

# --- Freight Rate Endpoints ---

@router.get("/rates", response_model=List[schemas.logistics.FreightRate])
def compare_freight_rates(
    *,
    db: Session = Depends(deps.get_db),
    origin: str,
    destination: str,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Compare freight rates between origin and destination.
    """
    rates = crud.logistics.freight_rate.get_rates(db, origin=origin, destination=destination)
    return rates

@router.post("/rates", response_model=schemas.logistics.FreightRate)
def create_freight_rate(
    *,
    db: Session = Depends(deps.get_db),
    rate_in: schemas.logistics.FreightRateCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Add a new freight rate (Admin/Logistics Partner only).
    """
    # In a real app, check for role here
    rate = crud.logistics.freight_rate.create(db, obj_in=rate_in)
    return rate
