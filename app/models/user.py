"""User Models"""
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserRole(str, Enum):
    """User Role"""
    CUSTOMER = "customer"
    CRM_ADMIN = "crm_admin"


class User(BaseModel):
    """User Model"""
    id: Optional[int] = None
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password_hash: str
    role: UserRole
    is_active: bool = True
    
    # Customer bağlantısı (müşteri ise)
    customer_id: Optional[int] = None
    customer_type: Optional[str] = None  # individual veya corporate
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "ahmet.yilmaz",
                "email": "ahmet.yilmaz@example.com",
                "password_hash": "$2b$12$...",
                "role": "customer",
                "is_active": True,
                "customer_id": 1,
                "customer_type": "individual"
            }
        }
