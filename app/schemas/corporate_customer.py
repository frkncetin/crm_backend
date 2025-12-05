"""Corporate Customer Schemas for API Request/Response"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from app.models.customer import CustomerType, Sector, ImportanceLevel


class CorporateCustomerCreate(BaseModel):
    """Kurumsal Müşteri Oluşturma Request Schema"""
    company_name: str = Field(..., min_length=2, max_length=200)
    tax_number: str = Field(..., min_length=10, max_length=20)
    email: EmailStr
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    website: Optional[str] = Field(None, max_length=200)
    sector: Sector
    employee_count: Optional[int] = Field(None, ge=1)
    annual_revenue: Optional[float] = Field(None, ge=0)
    importance_level: ImportanceLevel = ImportanceLevel.MEDIUM
    account_manager_id: int = Field(..., description="Müşteri Sorumlusu ID")
    contact_person_name: Optional[str] = Field(None, max_length=100)
    contact_person_title: Optional[str] = Field(None, max_length=100)
    contact_person_phone: Optional[str] = Field(None, max_length=20)
    contact_person_email: Optional[EmailStr] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "company_name": "ABC Teknoloji A.Ş.",
                "tax_number": "1234567890",
                "email": "info@abcteknoloji.com",
                "phone": "+902121234567",
                "address": "Maslak Mah. Büyükdere Cad. No:100",
                "city": "İstanbul",
                "country": "Türkiye",
                "website": "https://www.abcteknoloji.com",
                "sector": "technology",
                "employee_count": 150,
                "annual_revenue": 5000000.0,
                "importance_level": "high",
                "account_manager_id": 1,
                "contact_person_name": "Mehmet Yılmaz",
                "contact_person_title": "Genel Müdür",
                "contact_person_phone": "+905551234567",
                "contact_person_email": "mehmet.yilmaz@abcteknoloji.com"
            }
        }


class CorporateCustomerUpdate(BaseModel):
    """Kurumsal Müşteri Güncelleme Request Schema"""
    company_name: Optional[str] = Field(None, min_length=2, max_length=200)
    tax_number: Optional[str] = Field(None, min_length=10, max_length=20)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    website: Optional[str] = Field(None, max_length=200)
    sector: Optional[Sector] = None
    employee_count: Optional[int] = Field(None, ge=1)
    annual_revenue: Optional[float] = Field(None, ge=0)
    importance_level: Optional[ImportanceLevel] = None
    is_active: Optional[bool] = None
    account_manager_id: Optional[int] = None
    contact_person_name: Optional[str] = Field(None, max_length=100)
    contact_person_title: Optional[str] = Field(None, max_length=100)
    contact_person_phone: Optional[str] = Field(None, max_length=20)
    contact_person_email: Optional[EmailStr] = None


class CorporateCustomerResponse(BaseModel):
    """Kurumsal Müşteri Response Schema"""
    id: int
    customer_type: CustomerType = CustomerType.CORPORATE
    company_name: str
    tax_number: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    website: Optional[str] = None
    sector: Sector
    employee_count: Optional[int] = None
    annual_revenue: Optional[float] = None
    importance_level: ImportanceLevel
    is_active: bool = True
    account_manager_id: Optional[int] = None
    contact_person_name: Optional[str] = None
    contact_person_title: Optional[str] = None
    contact_person_phone: Optional[str] = None
    contact_person_email: Optional[EmailStr] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
