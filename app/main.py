from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="""
    Global Trade System (GTS) API
    
    ## Modules
    * **Auth**: Login, Register, MFA
    * **Users**: User management
    * **Trade Contracts**: Create and manage international trade agreements
    * **Products**: Product catalog and HS codes
    * **Logistics**: Shipment booking, tracking, and freight rates
    * **Compliance**: Customs declarations and trade documents
    * **Finance**: Payments, Wallets, Letters of Credit
    * **Risk**: Risk profiles, Insurance, Fraud alerts
    * **Documents**: Versioned document storage and e-signatures
    * **Notifications**: System alerts and workflow events
    """,
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {
        "message": "Welcome to Global Trade System (GTS) API",
        "docs": "/docs",
        "redoc": "/redoc"
    }
