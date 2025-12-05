"""Opportunity Management Endpoints"""
from fastapi import APIRouter, HTTPException, Query, status
from typing import Optional
from app.schemas.opportunity import (
    OpportunityCreate,
    OpportunityUpdate,
    OpportunityStageUpdate,
    OpportunityCloseRequest,
    OpportunityResponse
)
from app.models.opportunity import OpportunityStage, OpportunityPriority
from app.services.opportunity import opportunity_service

router = APIRouter(prefix="/opportunities", tags=["opportunities"])


@router.post(
    "/",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new opportunity",
    description="Creates a new sales opportunity"
)
async def create_opportunity(opportunity: OpportunityCreate):
    """
    Create a new sales opportunity.
    
    - **title**: Opportunity title (required)
    - **description**: Description
    - **customer_id**: Customer ID (required)
    - **customer_type**: individual or corporate (required)
    - **owner_id**: Account Manager ID
    - **estimated_value**: Estimated deal value (required)
    - **currency**: Currency (TRY, USD, EUR, GBP)
    - **probability**: Win probability 0-100 (default: 50)
    - **product_service**: Product/Service name
    - **quantity**: Quantity
    - **priority**: Priority level (low, medium, high, critical)
    - **expected_close_date**: Expected close date (required)
    - **notes**: Additional notes
    - **tags**: Comma-separated tags
    """
    new_opportunity = opportunity_service.create_opportunity(opportunity)
    return {
        "success": True,
        "message": "Opportunity created successfully",
        "data": new_opportunity
    }


@router.get(
    "/",
    response_model=dict,
    summary="Get all opportunities",
    description="Returns all opportunities with optional filtering"
)
async def get_all_opportunities(
    stage: Optional[OpportunityStage] = Query(None, description="Filter by stage"),
    priority: Optional[OpportunityPriority] = Query(None, description="Filter by priority"),
    owner_id: Optional[int] = Query(None, description="Filter by owner ID"),
    open_only: bool = Query(False, description="Show only open (not won/lost) opportunities")
):
    """
    Get all opportunities with optional filters.
    
    Query Parameters:
    - **stage**: Filter by pipeline stage
    - **priority**: Filter by priority level
    - **owner_id**: Filter by owner (Account Manager)
    - **open_only**: Show only open opportunities
    """
    if stage:
        opportunities = opportunity_service.get_opportunities_by_stage(stage)
    elif owner_id:
        opportunities = opportunity_service.get_opportunities_by_owner(owner_id)
    elif open_only:
        opportunities = opportunity_service.get_open_opportunities()
    else:
        opportunities = opportunity_service.get_all_opportunities()
    
    return {
        "success": True,
        "total": len(opportunities),
        "data": opportunities
    }


@router.get(
    "/customer/{customer_id}",
    response_model=dict,
    summary="Get opportunities by customer",
    description="Returns all opportunities for a specific customer"
)
async def get_opportunities_by_customer(
    customer_id: int,
    customer_type: str = Query(..., pattern="^(individual|corporate)$")
):
    """
    Get all opportunities for a specific customer.
    
    - **customer_id**: Customer ID
    - **customer_type**: individual or corporate
    """
    opportunities = opportunity_service.get_opportunities_by_customer(customer_id, customer_type)
    return {
        "success": True,
        "total": len(opportunities),
        "data": opportunities
    }


@router.get(
    "/pipeline",
    response_model=dict,
    summary="Get sales pipeline statistics",
    description="Returns pipeline statistics grouped by stages"
)
async def get_pipeline():
    """
    Get sales pipeline statistics.
    
    Returns:
    - Total opportunities count
    - Total estimated value
    - Total weighted value
    - Statistics for each pipeline stage
    """
    pipeline_data = opportunity_service.get_pipeline()
    return {
        "success": True,
        "data": pipeline_data
    }


@router.get(
    "/forecast",
    response_model=dict,
    summary="Get sales forecast",
    description="Returns sales forecast for a given period"
)
async def get_forecast(
    period: str = Query("current_month", pattern="^(current_month|next_month|quarter)$")
):
    """
    Get sales forecast for a period.
    
    - **period**: current_month, next_month, or quarter
    
    Returns:
    - Total expected value
    - Total weighted value
    - Expected wins count
    - Average win probability
    - Opportunities grouped by stage
    """
    forecast_data = opportunity_service.get_forecast(period)
    return {
        "success": True,
        "data": forecast_data
    }


@router.get(
    "/{opportunity_id}",
    response_model=dict,
    summary="Get opportunity by ID",
    description="Returns a specific opportunity"
)
async def get_opportunity(opportunity_id: int):
    """
    Get a specific opportunity by ID.
    
    - **opportunity_id**: Opportunity ID
    """
    opportunity = opportunity_service.get_opportunity_by_id(opportunity_id)
    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "data": opportunity
    }


@router.put(
    "/{opportunity_id}",
    response_model=dict,
    summary="Update opportunity",
    description="Updates an existing opportunity"
)
async def update_opportunity(opportunity_id: int, opportunity_update: OpportunityUpdate):
    """
    Update an opportunity.
    
    - **opportunity_id**: Opportunity ID
    - All fields are optional - only provided fields will be updated
    """
    updated_opportunity = opportunity_service.update_opportunity(opportunity_id, opportunity_update)
    if not updated_opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "message": "Opportunity updated successfully",
        "data": updated_opportunity
    }


@router.delete(
    "/{opportunity_id}",
    response_model=dict,
    summary="Delete opportunity",
    description="Deletes an opportunity"
)
async def delete_opportunity(opportunity_id: int):
    """
    Delete an opportunity.
    
    - **opportunity_id**: Opportunity ID
    """
    success = opportunity_service.delete_opportunity(opportunity_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "message": "Opportunity deleted successfully"
    }


@router.patch(
    "/{opportunity_id}/stage",
    response_model=dict,
    summary="Update opportunity stage",
    description="Moves opportunity to a different pipeline stage"
)
async def update_stage(opportunity_id: int, stage_update: OpportunityStageUpdate):
    """
    Update opportunity pipeline stage.
    
    - **opportunity_id**: Opportunity ID
    - **stage**: New stage (qualification, proposal, negotiation, demo, contract, closed_won, closed_lost)
    
    Note: Win probability is automatically adjusted based on stage.
    """
    updated_opportunity = opportunity_service.update_stage(opportunity_id, stage_update.stage)
    if not updated_opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "message": "Opportunity stage updated successfully",
        "data": updated_opportunity
    }


@router.patch(
    "/{opportunity_id}/won",
    response_model=dict,
    summary="Mark opportunity as won",
    description="Marks the opportunity as closed-won"
)
async def mark_as_won(opportunity_id: int):
    """
    Mark opportunity as won (closed-won).
    
    - **opportunity_id**: Opportunity ID
    
    Automatically:
    - Sets stage to CLOSED_WON
    - Sets probability to 100%
    - Records actual close date
    """
    won_opportunity = opportunity_service.mark_as_won(opportunity_id)
    if not won_opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "message": "Opportunity marked as won!",
        "data": won_opportunity
    }


@router.patch(
    "/{opportunity_id}/lost",
    response_model=dict,
    summary="Mark opportunity as lost",
    description="Marks the opportunity as closed-lost"
)
async def mark_as_lost(opportunity_id: int, close_request: OpportunityCloseRequest):
    """
    Mark opportunity as lost (closed-lost).
    
    - **opportunity_id**: Opportunity ID
    - **lost_reason**: Reason for losing (optional)
    
    Automatically:
    - Sets stage to CLOSED_LOST
    - Sets probability to 0%
    - Records actual close date
    """
    lost_opportunity = opportunity_service.mark_as_lost(opportunity_id, close_request.lost_reason)
    if not lost_opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Opportunity with ID {opportunity_id} not found"
        )
    return {
        "success": True,
        "message": "Opportunity marked as lost",
        "data": lost_opportunity
    }
