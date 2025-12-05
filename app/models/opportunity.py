"""Opportunity (Fırsat) Models"""
from datetime import datetime, date
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class OpportunityStage(str, Enum):
    """Satış Pipeline Aşamaları"""
    QUALIFICATION = "qualification"      # Yeterleme
    PROPOSAL = "proposal"                # Teklif
    NEGOTIATION = "negotiation"          # Görüşme
    DEMO = "demo"                        # Demo
    CONTRACT = "contract"                # Sözleşme
    CLOSED_WON = "closed_won"           # Kazanıldı
    CLOSED_LOST = "closed_lost"         # Kaybedildi


class OpportunityPriority(str, Enum):
    """Fırsat Önceliği"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Currency(str, Enum):
    """Para Birimi"""
    TRY = "TRY"
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"


class Opportunity(BaseModel):
    """Satış Fırsatı Model"""
    id: Optional[int] = None
    
    # Temel Bilgiler
    title: str = Field(..., min_length=3, max_length=200)
    description: Optional[str] = None
    
    # Müşteri ve Sahip
    customer_id: int = Field(..., gt=0)
    customer_type: str = Field(..., pattern="^(individual|corporate)$")  # individual veya corporate
    owner_id: Optional[int] = None  # Account Manager
    
    # Finansal Bilgiler
    estimated_value: float = Field(..., gt=0)
    currency: Currency = Currency.TRY
    probability: int = Field(default=50, ge=0, le=100)  # Kazanma olasılığı (%)
    weighted_value: float = Field(default=0.0, ge=0)  # estimated_value * (probability/100)
    
    # Ürün/Hizmet
    product_service: Optional[str] = None
    quantity: Optional[int] = Field(None, gt=0)
    
    # Pipeline Bilgileri
    stage: OpportunityStage = OpportunityStage.QUALIFICATION
    priority: OpportunityPriority = OpportunityPriority.MEDIUM
    
    # Tarihler
    expected_close_date: date
    actual_close_date: Optional[date] = None
    
    # Kazanma/Kaybetme Bilgileri
    is_won: bool = False
    is_lost: bool = False
    lost_reason: Optional[str] = None
    
    # Notlar ve Etiketler
    notes: Optional[str] = None
    tags: Optional[str] = None  # Virgülle ayrılmış
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "CRM Yazılımı Satışı - ABC Tech",
                "description": "Kurumsal CRM çözümü satış fırsatı",
                "customer_id": 1,
                "customer_type": "corporate",
                "owner_id": 1,
                "estimated_value": 150000.0,
                "currency": "TRY",
                "probability": 70,
                "weighted_value": 105000.0,
                "product_service": "CRM Software License",
                "quantity": 50,
                "stage": "negotiation",
                "priority": "high",
                "expected_close_date": "2025-12-31",
                "is_won": False,
                "is_lost": False
            }
        }
