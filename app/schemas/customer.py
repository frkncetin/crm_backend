"""Customer Schemas for API Request/Response"""
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from app.models.customer import CustomerType, Sector, ImportanceLevel


class CustomerBase(BaseModel):
    """Base Customer Schema"""
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    nat_id: str = Field(..., min_length=11, max_length=11)
    father_name: str = Field(..., min_length=2, max_length=50)
    birth_date: date
    sector: Optional[Sector] = None
    importance_level: ImportanceLevel = ImportanceLevel.MEDIUM


class CustomerCreate(CustomerBase):
    """Müşteri Oluşturma Request Schema"""
    password: str = Field(..., min_length=6, max_length=100)
    account_manager_id: int = Field(..., description="Müşteri Sorumlusu ID")
    
    class Config:
        json_schema_extra = {
            "example": {
                "first_name": "Ahmet",
                "last_name": "Yılmaz",
                "email": "ahmet.yilmaz@example.com",
                "phone": "+905551234567",
                "address": "Atatürk Cad. No:10 Daire:5",
                "city": "İstanbul",
                "country": "Türkiye",
                "password": "secure123",
                "nat_id": "12345678901",
                "father_name": "Mehmet",
                "birth_date": "1990-05-15",
                "sector": "technology",
                "importance_level": "medium",
                "account_manager_id": 1
            }
        }


class CustomerUpdate(BaseModel):
    """Müşteri Güncelleme Request Schema - Tüm alanlar opsiyonel"""
    first_name: Optional[str] = Field(None, min_length=2, max_length=50)
    last_name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    password: Optional[str] = Field(None, min_length=6, max_length=100)
    nat_id: Optional[str] = Field(None, min_length=11, max_length=11)
    father_name: Optional[str] = Field(None, min_length=2, max_length=50)
    birth_date: Optional[date] = None
    sector: Optional[Sector] = None
    importance_level: Optional[ImportanceLevel] = None
    is_active: Optional[bool] = None
    account_manager_id: Optional[int] = Field(None, description="Müşteri Sorumlusu ID")
    
    class Config:
        json_schema_extra = {
            "example": {
                "first_name": "Ahmet",
                "email": "ahmet.yeni@example.com",
                "phone": "+905551234567",
                "importance_level": "high",
                "account_manager_id": 2
            }
        }


class AccountManagerInfo(BaseModel):
    """Account Manager Bilgisi"""
    id: int
    first_name: str
    last_name: str
    full_name: str


class CustomerResponse(CustomerBase):
    """Müşteri Response Schema (şifre olmadan)"""
    id: int
    customer_type: CustomerType = CustomerType.INDIVIDUAL
    is_active: bool = True
    account_manager: Optional[AccountManagerInfo] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "customer_type": "individual",
                "first_name": "Ahmet",
                "last_name": "Yılmaz",
                "email": "ahmet.yilmaz@example.com",
                "phone": "+905551234567",
                "address": "Atatürk Cad. No:10 Daire:5",
                "city": "İstanbul",
                "country": "Türkiye",
                "nat_id": "12345678901",
                "father_name": "Mehmet",
                "birth_date": "1990-05-15",
                "sector": "technology",
                "importance_level": "medium",
                "is_active": True,
                "account_manager": {
                    "id": 1,
                    "first_name": "Ayşe",
                    "last_name": "Kara",
                    "full_name": "Ayşe Kara"
                },
                "created_at": "2025-11-28T10:00:00",
                "updated_at": None
            }
        }


class CustomerListResponse(BaseModel):
    """Müşteri Listesi Response Schema"""
    total: int
    customers: list[CustomerResponse]
    
    class Config:
        json_schema_extra = {
            "example": {
                "total": 2,
                "customers": [
                    {
                        "id": 1,
                        "first_name": "Ahmet",
                        "last_name": "Yılmaz",
                        "email": "ahmet.yilmaz@example.com",
                        "nat_id": "12345678901",
                        "father_name": "Mehmet",
                        "birth_date": "1990-05-15"
                    }
                ]
            }
        }


class MessageResponse(BaseModel):
    """Genel Mesaj Response Schema"""
    success: bool
    message: str
    data: Optional[dict] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "İşlem başarıyla tamamlandı",
                "data": None
            }
        }
