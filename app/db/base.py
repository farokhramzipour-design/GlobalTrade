# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base
from app.models.user import User
from app.models.audit_log import AuditLog
from app.models.trade_contract import TradeContract
from app.models.product import Product
from app.models.logistics import Shipment, FreightRate
from app.models.compliance import CustomsDeclaration, TradeDocument, ComplianceCheck
from app.models.finance import Payment, Wallet, LetterOfCredit
from app.models.risk import RiskProfile, InsurancePolicy, InsuranceClaim, FraudAlert
from app.models.document import DocumentVersion
from app.models.notification import Notification
