from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.post("/versions", response_model=schemas.document.DocumentVersion)
def create_document_version(
    *,
    db: Session = Depends(deps.get_db),
    version_in: schemas.document.DocumentVersionCreate,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Upload a new version of a document.
    """
    # In a real app, you'd handle file upload here and store metadata
    version = models.document.DocumentVersion(
        **version_in.dict(),
        uploaded_by=current_user.id
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    return version

@router.get("/{document_id}/versions", response_model=List[schemas.document.DocumentVersion])
def read_document_versions(
    *,
    db: Session = Depends(deps.get_db),
    document_id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get version history for a document.
    """
    versions = crud.document.document_version.get_by_document(db, document_id=document_id)
    return versions

@router.post("/{version_id}/sign", response_model=schemas.document.DocumentVersion)
def sign_document_version(
    *,
    db: Session = Depends(deps.get_db),
    version_id: int,
    signature_metadata: str,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    E-sign a specific document version.
    """
    version = crud.document.document_version.get(db, id=version_id)
    if not version:
        raise HTTPException(status_code=404, detail="Document version not found")
        
    version.is_signed = True
    version.signature_metadata = signature_metadata
    db.commit()
    db.refresh(version)
    return version
