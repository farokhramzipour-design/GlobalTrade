from typing import List
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.document import DocumentVersion
from app.schemas.document import DocumentVersionCreate

class CRUDDocumentVersion(CRUDBase[DocumentVersion, DocumentVersionCreate, DocumentVersionCreate]):
    def get_by_document(self, db: Session, *, document_id: int) -> List[DocumentVersion]:
        return db.query(self.model).filter(DocumentVersion.document_id == document_id).order_by(DocumentVersion.version_number.desc()).all()

document_version = CRUDDocumentVersion(DocumentVersion)
