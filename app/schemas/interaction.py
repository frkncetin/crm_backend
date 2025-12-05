"""Customer Interaction Schemas for API Request/Response"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from app.models.interaction import InteractionType


class InteractionCreate(BaseModel):
    """Etkileşim Oluşturma Request Schema"""
    customer_id: int
    interaction_type: InteractionType
    subject: str = Field(..., min_length=2, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    interaction_date: datetime = Field(default_factory=datetime.now)
    duration_minutes: Optional[int] = Field(None, ge=0)
    location: Optional[str] = Field(None, max_length=200)
    attendees: Optional[str] = Field(None, max_length=500)
    outcome: Optional[str] = Field(None, max_length=1000)
    follow_up_required: bool = False
    follow_up_date: Optional[datetime] = None
    created_by: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "customer_id": 1,
                "interaction_type": "meeting",
                "subject": "Ürün Demo Toplantısı",
                "description": "Yeni ürün özelliklerinin tanıtımı yapıldı",
                "interaction_date": "2025-11-28T14:30:00",
                "duration_minutes": 60,
                "location": "Müşteri Ofisi - Maslak",
                "attendees": "Ahmet Yılmaz, Mehmet Demir",
                "outcome": "Müşteri ürünle ilgilendi, teklif hazırlanacak",
                "follow_up_required": True,
                "follow_up_date": "2025-12-05T10:00:00"
            }
        }


class InteractionUpdate(BaseModel):
    """Etkileşim Güncelleme Request Schema"""
    interaction_type: Optional[InteractionType] = None
    subject: Optional[str] = Field(None, min_length=2, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    interaction_date: Optional[datetime] = None
    duration_minutes: Optional[int] = Field(None, ge=0)
    location: Optional[str] = Field(None, max_length=200)
    attendees: Optional[str] = Field(None, max_length=500)
    outcome: Optional[str] = Field(None, max_length=1000)
    follow_up_required: Optional[bool] = None
    follow_up_date: Optional[datetime] = None


class InteractionResponse(BaseModel):
    """Etkileşim Response Schema"""
    id: int
    customer_id: int
    interaction_type: InteractionType
    subject: str
    description: Optional[str] = None
    interaction_date: datetime
    duration_minutes: Optional[int] = None
    location: Optional[str] = None
    attendees: Optional[str] = None
    outcome: Optional[str] = None
    follow_up_required: bool
    follow_up_date: Optional[datetime] = None
    created_by: Optional[int] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class InteractionListResponse(BaseModel):
    """Etkileşim Listesi Response Schema"""
    total: int
    interactions: list[InteractionResponse]
