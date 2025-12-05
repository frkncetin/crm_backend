"""Lead (Potansiyel Müşteri) Models"""
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class LeadSource(str, Enum):
    """Lead Kaynağı"""
    WEB = "web"
    REFERRAL = "referral"
    CAMPAIGN = "campaign"
    COLD_CALL = "cold_call"
    SOCIAL_MEDIA = "social_media"
    EVENT = "event"
    PARTNER = "partner"
    OTHER = "other"


class LeadStatus(str, Enum):
    """Lead Durumu"""
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    UNQUALIFIED = "unqualified"
    CONVERTED = "converted"


class LeadScore(str, Enum):
    """Lead Puanı Kategorisi"""
    COLD = "cold"          # 0-25
    WARM = "warm"          # 26-50
    HOT = "hot"            # 51-75
    VERY_HOT = "very_hot"  # 76-100


class Lead(BaseModel):
    """Potansiyel Müşteri (Lead) Model"""
    id: Optional[int] = None
    
    # Temel Bilgiler
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    phone: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    
    # Lead Bilgileri
    source: LeadSource
    status: LeadStatus = LeadStatus.NEW
    description: Optional[str] = None
    first_contact_date: datetime
    
    # Puanlama
    score: int = Field(default=0, ge=0, le=100)
    score_category: LeadScore = LeadScore.COLD
    
    # İlişkiler
    owner_id: Optional[int] = None  # Account Manager
    
    # Dönüşüm Bilgileri
    converted_customer_id: Optional[int] = None
    converted_date: Optional[datetime] = None
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "first_name": "Ali",
                "last_name": "Yılmaz",
                "email": "ali.yilmaz@example.com",
                "phone": "+90 532 123 4567",
                "company_name": "Example Tech",
                "job_title": "IT Manager",
                "source": "web",
                "status": "new",
                "description": "Web sitesinden demo talebi",
                "first_contact_date": "2025-11-28T10:00:00",
                "score": 45,
                "score_category": "warm",
                "owner_id": 1
            }
        }
