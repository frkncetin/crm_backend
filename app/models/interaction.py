"""Customer Interaction Model"""
from datetime import datetime
from typing import Optional
from enum import Enum
from pydantic import BaseModel, Field


class InteractionType(str, Enum):
    """Etkileşim Tipi"""
    MEETING = "meeting"       # Toplantı
    CALL = "call"            # Telefon Görüşmesi
    EMAIL = "email"          # E-posta
    NOTE = "note"            # Not
    TASK = "task"            # Görev
    DEMO = "demo"            # Demo/Sunum
    VISIT = "visit"          # Ziyaret
    OTHER = "other"          # Diğer


class CustomerInteraction(BaseModel):
    """Müşteri Etkileşim Modeli"""
    
    id: Optional[int] = None
    customer_id: int = Field(..., description="Müşteri ID")
    interaction_type: InteractionType = Field(..., description="Etkileşim tipi")
    subject: str = Field(..., min_length=2, max_length=200, description="Konu")
    description: Optional[str] = Field(None, max_length=2000, description="Açıklama")
    interaction_date: datetime = Field(default_factory=datetime.now, description="Etkileşim tarihi")
    duration_minutes: Optional[int] = Field(None, ge=0, description="Süre (dakika)")
    location: Optional[str] = Field(None, max_length=200, description="Konum")
    attendees: Optional[str] = Field(None, max_length=500, description="Katılımcılar")
    outcome: Optional[str] = Field(None, max_length=1000, description="Sonuç/Notlar")
    follow_up_required: bool = Field(default=False, description="Takip gerekli mi?")
    follow_up_date: Optional[datetime] = Field(None, description="Takip tarihi")
    created_by: Optional[int] = Field(None, description="Oluşturan kullanıcı ID")
    created_at: datetime = Field(default_factory=datetime.now, description="Oluşturulma tarihi")
    updated_at: Optional[datetime] = Field(None, description="Güncellenme tarihi")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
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
                "follow_up_date": "2025-12-05T10:00:00",
                "created_by": 1
            }
        }
