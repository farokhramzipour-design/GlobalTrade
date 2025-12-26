from sqlalchemy import Column, Integer, String, Float
from app.db.base_class import Base

class Product(Base):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    hs_code = Column(String, index=True, nullable=False)
    country_of_origin = Column(String, nullable=False)
    unit_price = Column(Float, nullable=False)
    description = Column(String, nullable=True)
    
    # Potential future fields for compliance
    # is_restricted = Column(Boolean, default=False)
    # duty_rate = Column(Float, default=0.0)
