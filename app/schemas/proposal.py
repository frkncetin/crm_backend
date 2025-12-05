"""Proposal (Teklif) Schemas"""
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field
from app.models.proposal import ProposalStatus


class ProposalBase(BaseModel):
    """Proposal Base Schema"""
    opportunity_id: int = Field(..., gt=0)
    title: str = Field(..., min_length=3, max_length=200)
    description: Optional[str] = None
    amount: float = Field(..., gt=0)
    currency: str = Field(default="TRY")
    discount_percentage: Optional[float] = Field(None, ge=0, le=100)
    discount_amount: Optional[float] = Field(None, ge=0)
    valid_from: date = Field(default_factory=date.today)
    valid_until: date
    document_url: Optional[str] = None
    document_name: Optional[str] = None
    terms_and_conditions: Optional[str] = None
    notes: Optional[str] = None


class ProposalCreate(ProposalBase):
    """Proposal Create Schema"""
    created_by: Optional[int] = None


class ProposalUpdate(BaseModel):
    """Proposal Update Schema"""
    title: Optional[str] = Field(None, min_length=3, max_length=200)
    description: Optional[str] = None
    amount: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = None
    discount_percentage: Optional[float] = Field(None, ge=0, le=100)
    discount_amount: Optional[float] = Field(None, ge=0)
    valid_from: Optional[date] = None
    valid_until: Optional[date] = None
    document_url: Optional[str] = None
    document_name: Optional[str] = None
    status: Optional[ProposalStatus] = None
    terms_and_conditions: Optional[str] = None
    notes: Optional[str] = None


class ProposalResponse(BaseModel):
    """Proposal Response Schema"""
    id: int
    opportunity_id: int
    title: str
    description: Optional[str]
    amount: float
    currency: str
    discount_percentage: Optional[float]
    discount_amount: Optional[float]
    final_amount: float
    valid_from: date
    valid_until: date
    document_url: Optional[str]
    document_name: Optional[str]
    status: ProposalStatus
    terms_and_conditions: Optional[str]
    notes: Optional[str]
    created_by: Optional[int]
    created_at: str
    updated_at: Optional[str]
    sent_at: Optional[str]
    viewed_at: Optional[str]
    responded_at: Optional[str]


class ProposalListResponse(BaseModel):
    """Proposal List Response"""
    total: int
    proposals: list[ProposalResponse]
