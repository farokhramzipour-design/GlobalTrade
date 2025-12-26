from typing import List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.finance import Payment, Wallet, LetterOfCredit
from app.schemas.finance import PaymentCreate, PaymentUpdate, LetterOfCreditCreate

class CRUDPayment(CRUDBase[Payment, PaymentCreate, PaymentUpdate]):
    def get_by_contract(self, db: Session, *, contract_id: int) -> List[Payment]:
        return db.query(self.model).filter(Payment.trade_contract_id == contract_id).all()

class CRUDWallet(CRUDBase[Wallet, Wallet, Wallet]): # Simplified schemas
    def get_by_user(self, db: Session, *, user_id: int) -> Optional[Wallet]:
        return db.query(self.model).filter(Wallet.user_id == user_id).first()

class CRUDLetterOfCredit(CRUDBase[LetterOfCredit, LetterOfCreditCreate, LetterOfCreditCreate]):
    def get_by_contract(self, db: Session, *, contract_id: int) -> List[LetterOfCredit]:
        return db.query(self.model).filter(LetterOfCredit.trade_contract_id == contract_id).all()

payment = CRUDPayment(Payment)
wallet = CRUDWallet(Wallet)
letter_of_credit = CRUDLetterOfCredit(LetterOfCredit)
