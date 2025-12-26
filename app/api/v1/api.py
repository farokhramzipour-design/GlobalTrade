from fastapi import APIRouter
from app.api.v1.endpoints import users, auth, trade_contracts, products, logistics, compliance, finance, risk, documents, notifications

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(trade_contracts.router, prefix="/trade-contracts", tags=["trade-contracts"])
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(logistics.router, prefix="/logistics", tags=["logistics"])
api_router.include_router(compliance.router, prefix="/compliance", tags=["compliance"])
api_router.include_router(finance.router, prefix="/finance", tags=["finance"])
api_router.include_router(risk.router, prefix="/risk", tags=["risk"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
