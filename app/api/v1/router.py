"""API v1 Router Configuration"""
from fastapi import APIRouter
from app.api.v1.endpoints import (
    auth,
    customers, 
    account_managers, 
    interactions, 
    corporate_customers, 
    leads,
    opportunities,
    proposals
)

api_router = APIRouter()

# Authentication endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])

# Individual Customer endpoints'lerini ekle
api_router.include_router(customers.router)

# Corporate Customer endpoints'lerini ekle
api_router.include_router(corporate_customers.router)

# Account Manager endpoints'lerini ekle
api_router.include_router(account_managers.router)

# Customer Interaction endpoints'lerini ekle
api_router.include_router(interactions.router)

# Lead (Potansiyel Müşteri) endpoints'lerini ekle
api_router.include_router(leads.router)

# Opportunity (Satış Fırsatı) endpoints'lerini ekle
api_router.include_router(opportunities.router)

# Proposal (Teklif) endpoints'lerini ekle
api_router.include_router(proposals.router)
