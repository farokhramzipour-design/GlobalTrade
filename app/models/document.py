from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class DocumentVersion(Base):
    id = Column(Integer, primary_key=True, index=True)
    # Linking to the existing TradeDocument model in compliance.py would be ideal,
    # but for separation, we can treat this as the detailed versioning system.
    # We'll link it to the generic 'trade_document' ID if needed, or just keep it standalone for now.
    # For this implementation, let's assume it extends the TradeDocument concept.
    
    document_id = Column(Integer, ForeignKey("tradedocument.id"), nullable=False)
    version_number = Column(Integer, nullable=False)
    file_url = Column(String, nullable=False)
    uploaded_by = Column(Integer, ForeignKey("user.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    ocr_text = Column(Text, nullable=True)
    is_signed = Column(Boolean, default=False)
    signature_metadata = Column(Text, nullable=True) # JSON string of signature details
    
    trade_document = relationship("TradeDocument")
    uploader = relationship("User")
