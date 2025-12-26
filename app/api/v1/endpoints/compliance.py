from typing import Any, List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.models.compliance import DeclarationStatus

router = APIRouter()

# --- Customs Declarations ---

@router.post("/declarations", response_model=schemas.compliance.CustomsDeclaration)
def create_declaration(
    *,
    db: Session = Depends(deps.get_db),
    declaration_in: schemas.compliance.CustomsDeclarationCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create a new customs declaration (Import/Export).
    """
    # Verify shipment exists
    shipment = crud.logistics.shipment.get(db, id=declaration_in.shipment_id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
        
    declaration = crud.compliance.customs_declaration.create(db, obj_in=declaration_in)
    return declaration

@router.get("/declarations/shipment/{shipment_id}", response_model=List[schemas.compliance.CustomsDeclaration])
def read_declarations_by_shipment(
    *,
    db: Session = Depends(deps.get_db),
    shipment_id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get all declarations for a specific shipment.
    """
    declarations = crud.compliance.customs_declaration.get_by_shipment(db, shipment_id=shipment_id)
    return declarations

@router.put("/declarations/{id}/status", response_model=schemas.compliance.CustomsDeclaration)
def update_declaration_status(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    status: DeclarationStatus,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update declaration status (e.g., SUBMITTED -> CLEARED).
    """
    declaration = crud.compliance.customs_declaration.get(db, id=id)
    if not declaration:
        raise HTTPException(status_code=404, detail="Declaration not found")
    
    update_data = {"status": status}
    if status == DeclarationStatus.SUBMITTED:
        update_data["submission_date"] = datetime.utcnow()
    elif status == DeclarationStatus.CLEARED:
        update_data["clearance_date"] = datetime.utcnow()
        
    declaration = crud.compliance.customs_declaration.update(db, db_obj=declaration, obj_in=update_data)
    return declaration

# --- Trade Documents ---

@router.post("/documents", response_model=schemas.compliance.TradeDocument)
def upload_document(
    *,
    db: Session = Depends(deps.get_db),
    document_in: schemas.compliance.TradeDocumentCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Upload a trade document (metadata only for now).
    """
    # Verify contract exists
    contract = crud.trade_contract.get(db, id=document_in.trade_contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Trade Contract not found")
        
    document = crud.compliance.trade_document.create(db, obj_in=document_in)
    return document

@router.get("/documents/contract/{contract_id}", response_model=List[schemas.compliance.TradeDocument])
def read_documents_by_contract(
    *,
    db: Session = Depends(deps.get_db),
    contract_id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    List all documents for a contract.
    """
    documents = crud.compliance.trade_document.get_by_contract(db, contract_id=contract_id)
    return documents

# --- Compliance Checks ---

@router.post("/checks/sanctions", response_model=schemas.compliance.ComplianceCheck)
def check_sanctions(
    *,
    db: Session = Depends(deps.get_db),
    check_in: schemas.compliance.ComplianceCheckCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Perform a sanctions/embargo check on an entity.
    """
    # Mock logic for demonstration
    status = "PASSED"
    details = "No sanctions found."
    
    # Simple mock rule: if country is "XX", flag it
    if check_in.country_code.upper() in ["XX", "YY"]:
        status = "FLAGGED"
        details = "Country is on the restricted list."
        
    check_obj = models.compliance.ComplianceCheck(
        entity_name=check_in.entity_name,
        country_code=check_in.country_code,
        status=status,
        details=details
    )
    db.add(check_obj)
    db.commit()
    db.refresh(check_obj)
    return check_obj
