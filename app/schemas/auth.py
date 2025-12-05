"""Authentication Schemas"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from app.models.user import UserRole


class LoginRequest(BaseModel):
    """Login Request"""
    username: str = Field(..., min_length=3)
    password: str = Field(..., min_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "admin",
                "password": "admin123"
            }
        }


class RegisterRequest(BaseModel):
    """Register Request"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)
    role: UserRole = UserRole.CUSTOMER
    
    # Müşteri ise customer_id gerekli
    customer_id: Optional[int] = None
    customer_type: Optional[str] = Field(None, pattern="^(individual|corporate)$")
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "ahmet.yilmaz",
                "email": "ahmet.yilmaz@example.com",
                "password": "securepass123",
                "role": "customer",
                "customer_id": 1,
                "customer_type": "individual"
            }
        }


class TokenData(BaseModel):
    """Token Data"""
    user_id: int
    username: str
    email: str
    role: UserRole


class LoginResponse(BaseModel):
    """Login Response"""
    access_token: str
    token_type: str = "bearer"
    user: "UserResponse"


class UserResponse(BaseModel):
    """User Response (without password)"""
    id: int
    username: str
    email: EmailStr
    role: UserRole
    is_active: bool
    customer_id: Optional[int] = None
    customer_type: Optional[str] = None
    created_at: datetime
    last_login: Optional[datetime] = None


# Update forward references
LoginResponse.model_rebuild()
