"""Opportunity (Fırsat) Schemas"""
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field
from app.models.opportunity import OpportunityStage, OpportunityPriority, Currency


class OpportunityBase(BaseModel):
    """Opportunity Base Schema"""
    title: str = Field(..., min_length=3, max_length=200)
    description: Optional[str] = None
    customer_id: int = Field(..., gt=0)
    customer_type: str = Field(..., pattern="^(individual|corporate)$")
    estimated_value: float = Field(..., gt=0)
    currency: Currency = Currency.TRY
    product_service: Optional[str] = None
    quantity: Optional[int] = Field(None, gt=0)
    priority: OpportunityPriority = OpportunityPriority.MEDIUM
    expected_close_date: date
    notes: Optional[str] = None
    tags: Optional[str] = None


class OpportunityCreate(OpportunityBase):
    """Opportunity Create Schema"""
    owner_id: Optional[int] = None
    probability: Optional[int] = Field(50, ge=0, le=100)


class OpportunityUpdate(BaseModel):
    """Opportunity Update Schema"""
    title: Optional[str] = Field(None, min_length=3, max_length=200)
    description: Optional[str] = None
    estimated_value: Optional[float] = Field(None, gt=0)
    currency: Optional[Currency] = None
    probability: Optional[int] = Field(None, ge=0, le=100)
    product_service: Optional[str] = None
    quantity: Optional[int] = Field(None, gt=0)
    stage: Optional[OpportunityStage] = None
    priority: Optional[OpportunityPriority] = None
    expected_close_date: Optional[date] = None
    owner_id: Optional[int] = None
    notes: Optional[str] = None
    tags: Optional[str] = None


class OpportunityStageUpdate(BaseModel):
    """Opportunity Stage Update Schema"""
    stage: OpportunityStage


class OpportunityCloseRequest(BaseModel):
    """Opportunity Close (Won/Lost) Request"""
    lost_reason: Optional[str] = None


class CustomerInfo(BaseModel):
    """Customer Info Schema"""
    id: int
    name: str
    email: str
    customer_type: str


class OwnerInfo(BaseModel):
    """Owner Info Schema"""
    id: int
    first_name: str
    last_name: str
    full_name: str


class OpportunityResponse(BaseModel):
    """Opportunity Response Schema"""
    id: int
    title: str
    description: Optional[str]
    customer_id: int
    customer_type: str
    customer: Optional[CustomerInfo]
    owner_id: Optional[int]
    owner: Optional[OwnerInfo]
    estimated_value: float
    currency: Currency
    probability: int
    weighted_value: float
    product_service: Optional[str]
    quantity: Optional[int]
    stage: OpportunityStage
    priority: OpportunityPriority
    expected_close_date: date
    actual_close_date: Optional[date]
    is_won: bool
    is_lost: bool
    lost_reason: Optional[str]
    notes: Optional[str]
    tags: Optional[str]
    created_at: str
    updated_at: Optional[str]


class OpportunityListResponse(BaseModel):
    """Opportunity List Response"""
    total: int
    opportunities: list[OpportunityResponse]


class PipelineStageStats(BaseModel):
    """Pipeline Stage Statistics"""
    stage: OpportunityStage
    count: int
    total_value: float
    weighted_value: float
    avg_probability: float


class PipelineResponse(BaseModel):
    """Pipeline Response"""
    total_opportunities: int
    total_value: float
    total_weighted_value: float
    stages: list[PipelineStageStats]


class ForecastResponse(BaseModel):
    """Sales Forecast Response"""
    period: str
    total_expected_value: float
    total_weighted_value: float
    expected_wins: int
    win_probability_avg: float
    opportunities_by_stage: dict[str, int]
