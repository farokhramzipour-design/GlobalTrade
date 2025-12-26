from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class DocumentVersionBase(BaseModel):
    document_id: int
    version_number: int
    file_url: str
    ocr_text: Optional[str] = None
    is_signed: bool = False
    signature_metadata: Optional[str] = None

class DocumentVersionCreate(DocumentVersionBase):
    pass

class DocumentVersion(DocumentVersionBase):
    id: int
    uploaded_by: int
    created_at: datetime

    class Config:
        from_attributes = True
