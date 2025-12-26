from typing import List
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.compliance import CustomsDeclaration, TradeDocument, ComplianceCheck
from app.schemas.compliance import CustomsDeclarationCreate, CustomsDeclarationUpdate, TradeDocumentCreate, ComplianceCheckCreate

class CRUDCustomsDeclaration(CRUDBase[CustomsDeclaration, CustomsDeclarationCreate, CustomsDeclarationUpdate]):
    def get_by_shipment(self, db: Session, *, shipment_id: int) -> List[CustomsDeclaration]:
        return db.query(self.model).filter(CustomsDeclaration.shipment_id == shipment_id).all()

class CRUDTradeDocument(CRUDBase[TradeDocument, TradeDocumentCreate, TradeDocumentCreate]):
    def get_by_contract(self, db: Session, *, contract_id: int) -> List[TradeDocument]:
        return db.query(self.model).filter(TradeDocument.trade_contract_id == contract_id).all()

class CRUDComplianceCheck(CRUDBase[ComplianceCheck, ComplianceCheckCreate, ComplianceCheckCreate]):
    pass

customs_declaration = CRUDCustomsDeclaration(CustomsDeclaration)
trade_document = CRUDTradeDocument(TradeDocument)
compliance_check = CRUDComplianceCheck(ComplianceCheck)
