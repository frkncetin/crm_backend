"""Lead Management Endpoints"""
from fastapi import APIRouter, HTTPException, Query, status
from typing import List, Optional
from app.schemas.lead import (
    LeadCreate,
    LeadUpdate,
    LeadResponse,
    LeadConvertRequest,
    LeadAssignOwnerRequest
)
from app.models.lead import LeadSource, LeadStatus, LeadScore
from app.services.lead import lead_service

router = APIRouter(prefix="/leads", tags=["leads"])


@router.post(
    "/",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new lead",
    description="Creates a new lead (potential customer) with the provided information"
)
async def create_lead(lead: LeadCreate):
    """
    Create a new lead.
    
    - **first_name**: First name (required)
    - **last_name**: Last name (required)
    - **email**: Email address (required, unique)
    - **phone**: Contact phone number
    - **company_name**: Company name (if applicable)
    - **job_title**: Job title/position
    - **source**: Lead source (web, referral, campaign, cold_call, social_media, event, partner, other)
    - **description**: Lead description/notes
    - **first_contact_date**: First contact date (ISO format)
    - **owner_id**: Assigned owner (Account Manager) ID
    """
    new_lead = lead_service.create_lead(lead)
    return {
        "success": True,
        "message": "Lead created successfully",
        "data": new_lead
    }


@router.get(
    "/",
    response_model=dict,
    summary="Get all leads",
    description="Returns a list of all leads with optional filtering by status or source"
)
async def get_all_leads(
    status: Optional[LeadStatus] = Query(None, description="Filter by status"),
    source: Optional[LeadSource] = Query(None, description="Filter by source"),
    score_category: Optional[LeadScore] = Query(None, description="Filter by score category")
):
    """
    Get all leads with optional filters.
    
    Query Parameters:
    - **status**: Filter by lead status (new, contacted, qualified, unqualified, converted)
    - **source**: Filter by lead source (web, referral, campaign, etc.)
    - **score_category**: Filter by score category (cold, warm, hot, very_hot)
    """
    if status:
        leads = lead_service.get_leads_by_status(status)
    elif source:
        leads = lead_service.get_leads_by_source(source)
    elif score_category:
        leads = lead_service.get_leads_by_score(score_category)
    else:
        leads = lead_service.get_all_leads()
    
    return {
        "success": True,
        "total": len(leads),
        "data": leads
    }


@router.get(
    "/unassigned",
    response_model=dict,
    summary="Get unassigned leads",
    description="Returns leads that have not been assigned to any owner"
)
async def get_unassigned_leads():
    """
    Get all unassigned leads (no owner).
    """
    leads = lead_service.get_unassigned_leads()
    return {
        "success": True,
        "total": len(leads),
        "data": leads
    }


@router.get(
    "/owner/{owner_id}",
    response_model=dict,
    summary="Get leads by owner",
    description="Returns all leads assigned to a specific owner"
)
async def get_leads_by_owner(owner_id: int):
    """
    Get all leads assigned to a specific owner.
    
    - **owner_id**: Account Manager ID
    """
    leads = lead_service.get_leads_by_owner(owner_id)
    return {
        "success": True,
        "total": len(leads),
        "data": leads
    }


@router.get(
    "/{lead_id}",
    response_model=dict,
    summary="Get lead by ID",
    description="Returns a specific lead by ID"
)
async def get_lead(lead_id: int):
    """
    Get a specific lead by ID.
    
    - **lead_id**: ID of the lead to retrieve
    """
    lead = lead_service.get_lead_by_id(lead_id)
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "data": lead
    }


@router.put(
    "/{lead_id}",
    response_model=dict,
    summary="Update lead",
    description="Updates an existing lead"
)
async def update_lead(lead_id: int, lead_update: LeadUpdate):
    """
    Update a lead.
    
    - **lead_id**: ID of the lead to update
    - All fields are optional - only provided fields will be updated
    """
    updated_lead = lead_service.update_lead(lead_id, lead_update)
    if not updated_lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "message": "Lead updated successfully",
        "data": updated_lead
    }


@router.delete(
    "/{lead_id}",
    response_model=dict,
    summary="Delete lead",
    description="Deletes a lead"
)
async def delete_lead(lead_id: int):
    """
    Delete a lead.
    
    - **lead_id**: ID of the lead to delete
    """
    success = lead_service.delete_lead(lead_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "message": "Lead deleted successfully"
    }


@router.patch(
    "/{lead_id}/qualify",
    response_model=dict,
    summary="Qualify lead",
    description="Marks a lead as qualified"
)
async def qualify_lead(lead_id: int):
    """
    Qualify a lead (mark as qualified).
    
    - **lead_id**: ID of the lead to qualify
    """
    qualified_lead = lead_service.qualify_lead(lead_id)
    if not qualified_lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "message": "Lead qualified successfully",
        "data": qualified_lead
    }


@router.patch(
    "/{lead_id}/disqualify",
    response_model=dict,
    summary="Disqualify lead",
    description="Marks a lead as unqualified"
)
async def disqualify_lead(lead_id: int):
    """
    Disqualify a lead (mark as unqualified).
    
    - **lead_id**: ID of the lead to disqualify
    """
    disqualified_lead = lead_service.disqualify_lead(lead_id)
    if not disqualified_lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "message": "Lead disqualified successfully",
        "data": disqualified_lead
    }


@router.post(
    "/{lead_id}/convert-to-customer",
    response_model=dict,
    summary="Convert lead to customer",
    description="Converts a qualified lead to a customer (individual or corporate)"
)
async def convert_lead_to_customer(lead_id: int, convert_data: LeadConvertRequest):
    """
    Convert a qualified lead to a customer.
    
    - **lead_id**: ID of the lead to convert
    - **customer_type**: Type of customer (individual or corporate)
    - **account_manager_id**: Account manager to assign (optional, uses lead owner if not provided)
    
    For Individual Customer:
    - **nat_id**: TC Kimlik No (required)
    - **father_name**: Father name (optional)
    - **birth_date**: Birth date (optional)
    
    For Corporate Customer:
    - **tax_number**: Tax number (required)
    - **employee_count**: Number of employees (optional)
    - **annual_revenue**: Annual revenue (optional)
    - **contact_person**: Contact person name (optional)
    """
    result = lead_service.convert_lead_to_customer(lead_id, convert_data)
    return {
        "success": True,
        "message": "Lead converted to customer successfully",
        "data": result
    }


@router.patch(
    "/{lead_id}/assign-owner",
    response_model=dict,
    summary="Assign owner to lead",
    description="Assigns an owner (Account Manager) to a lead"
)
async def assign_owner(lead_id: int, assign_data: LeadAssignOwnerRequest):
    """
    Assign an owner to a lead.
    
    - **lead_id**: ID of the lead
    - **owner_id**: Account Manager ID to assign
    """
    updated_lead = lead_service.assign_owner(lead_id, assign_data.owner_id)
    if not updated_lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with ID {lead_id} not found"
        )
    return {
        "success": True,
        "message": "Owner assigned successfully",
        "data": updated_lead
    }
