"""Lead (Potansiyel Müşteri) Schemas"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from app.models.lead import LeadSource, LeadStatus, LeadScore


class LeadBase(BaseModel):
    """Lead Base Schema"""
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    phone: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    source: LeadSource
    description: Optional[str] = None
    first_contact_date: datetime


class LeadCreate(LeadBase):
    """Lead Create Schema"""
    owner_id: Optional[int] = None


class LeadUpdate(BaseModel):
    """Lead Update Schema"""
    first_name: Optional[str] = Field(None, min_length=2, max_length=50)
    last_name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    source: Optional[LeadSource] = None
    status: Optional[LeadStatus] = None
    description: Optional[str] = None
    first_contact_date: Optional[datetime] = None
    score: Optional[int] = Field(None, ge=0, le=100)
    owner_id: Optional[int] = None


class LeadResponse(BaseModel):
    """Lead Response Schema"""
    id: int
    first_name: str
    last_name: str
    full_name: str
    email: EmailStr
    phone: Optional[str]
    company_name: Optional[str]
    job_title: Optional[str]
    source: LeadSource
    status: LeadStatus
    description: Optional[str]
    first_contact_date: datetime
    score: int
    score_category: LeadScore
    owner_id: Optional[int]
    owner: Optional["OwnerInfo"] = None
    converted_customer_id: Optional[int]
    converted_date: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]


class OwnerInfo(BaseModel):
    """Owner (Account Manager) Info"""
    id: int
    first_name: str
    last_name: str
    full_name: str


class LeadConvertRequest(BaseModel):
    """Lead to Customer Conversion Request"""
    customer_type: str = Field(..., pattern="^(individual|corporate)$")
    account_manager_id: Optional[int] = None
    
    # Bireysel müşteri için
    nat_id: Optional[str] = None
    father_name: Optional[str] = None
    birth_date: Optional[str] = None
    
    # Kurumsal müşteri için
    tax_number: Optional[str] = None
    employee_count: Optional[int] = None
    annual_revenue: Optional[float] = None
    contact_person: Optional[str] = None


class LeadAssignOwnerRequest(BaseModel):
    """Lead Owner Assignment Request"""
    owner_id: int = Field(..., gt=0)


class LeadListResponse(BaseModel):
    """Lead List Response"""
    total: int
    leads: list[LeadResponse]


# Update forward references
LeadResponse.model_rebuild()
