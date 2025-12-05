"""Proposal (Teklif) Models"""
from datetime import datetime, date
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class ProposalStatus(str, Enum):
    """Teklif Durumu"""
    DRAFT = "draft"
    SENT = "sent"
    VIEWED = "viewed"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    EXPIRED = "expired"


class Proposal(BaseModel):
    """Teklif Dokümanı Model"""
    id: Optional[int] = None
    
    # İlişki
    opportunity_id: int = Field(..., gt=0)
    
    # Teklif Bilgileri
    title: str = Field(..., min_length=3, max_length=200)
    description: Optional[str] = None
    
    # Finansal Detaylar
    amount: float = Field(..., gt=0)
    currency: str = Field(default="TRY")
    discount_percentage: Optional[float] = Field(None, ge=0, le=100)
    discount_amount: Optional[float] = Field(None, ge=0)
    final_amount: float = Field(..., gt=0)
    
    # Geçerlilik
    valid_from: date = Field(default_factory=date.today)
    valid_until: date
    
    # Döküman
    document_url: Optional[str] = None
    document_name: Optional[str] = None
    
    # Durum
    status: ProposalStatus = ProposalStatus.DRAFT
    
    # Notlar
    terms_and_conditions: Optional[str] = None
    notes: Optional[str] = None
    
    # Metadata
    created_by: Optional[int] = None  # Account Manager ID
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    sent_at: Optional[datetime] = None
    viewed_at: Optional[datetime] = None
    responded_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "opportunity_id": 1,
                "title": "CRM Yazılımı Teklifi - ABC Tech",
                "description": "50 kullanıcı lisansı için CRM çözümü",
                "amount": 150000.0,
                "currency": "TRY",
                "discount_percentage": 10.0,
                "discount_amount": 15000.0,
                "final_amount": 135000.0,
                "valid_from": "2025-11-28",
                "valid_until": "2025-12-28",
                "document_url": "/documents/proposals/proposal_001.pdf",
                "status": "sent",
                "terms_and_conditions": "Ödeme 30 gün içinde yapılacaktır."
            }
        }
