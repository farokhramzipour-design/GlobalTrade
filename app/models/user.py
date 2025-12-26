from sqlalchemy import Column, Integer, String, Boolean, Enum
from app.db.base_class import Base
import enum

class UserRole(str, enum.Enum):
    SUPER_ADMIN = "Super Admin"
    COMPANY_ADMIN = "Company Admin"
    TRADE_OPERATOR = "Trade Operator"
    LOGISTICS_PARTNER = "Logistics Partner"
    CUSTOMS_BROKER = "Customs Broker"
    FINANCIAL_PARTNER = "Financial Partner"
    BUYER = "Buyer"
    SELLER = "Seller"

class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    is_superuser = Column(Boolean(), default=False)
    role = Column(Enum(UserRole), default=UserRole.TRADE_OPERATOR)
    mfa_secret = Column(String, nullable=True)
    mfa_enabled = Column(Boolean(), default=False)
