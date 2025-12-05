"""Proposal Management Endpoints"""
from fastapi import APIRouter, HTTPException, Query, status
from typing import Optional
from app.schemas.proposal import ProposalCreate, ProposalUpdate, ProposalResponse
from app.models.proposal import ProposalStatus
from app.services.proposal import proposal_service

router = APIRouter(prefix="/proposals", tags=["proposals"])


@router.post(
    "/",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new proposal",
    description="Creates a new proposal for an opportunity"
)
async def create_proposal(proposal: ProposalCreate):
    """
    Create a new proposal.
    
    - **opportunity_id**: Related opportunity ID (required)
    - **title**: Proposal title (required)
    - **description**: Proposal description
    - **amount**: Proposal amount (required)
    - **currency**: Currency (default: TRY)
    - **discount_percentage**: Discount percentage (0-100)
    - **discount_amount**: Discount amount
    - **valid_from**: Valid from date
    - **valid_until**: Valid until date (required)
    - **document_url**: Document URL/path
    - **document_name**: Document filename
    - **terms_and_conditions**: Terms and conditions
    - **notes**: Additional notes
    - **created_by**: Account Manager ID who created the proposal
    """
    new_proposal = proposal_service.create_proposal(proposal)
    return {
        "success": True,
        "message": "Proposal created successfully",
        "data": new_proposal
    }


@router.get(
    "/",
    response_model=dict,
    summary="Get all proposals",
    description="Returns all proposals with optional filtering"
)
async def get_all_proposals(
    status: Optional[ProposalStatus] = Query(None, description="Filter by status")
):
    """
    Get all proposals with optional filters.
    
    Query Parameters:
    - **status**: Filter by proposal status (draft, sent, viewed, accepted, rejected, expired)
    """
    if status:
        proposals = proposal_service.get_proposals_by_status(status)
    else:
        proposals = proposal_service.get_all_proposals()
    
    return {
        "success": True,
        "total": len(proposals),
        "data": proposals
    }


@router.get(
    "/opportunity/{opportunity_id}",
    response_model=dict,
    summary="Get proposals by opportunity",
    description="Returns all proposals for a specific opportunity"
)
async def get_proposals_by_opportunity(opportunity_id: int):
    """
    Get all proposals for a specific opportunity.
    
    - **opportunity_id**: Opportunity ID
    """
    proposals = proposal_service.get_proposals_by_opportunity(opportunity_id)
    return {
        "success": True,
        "total": len(proposals),
        "data": proposals
    }


@router.get(
    "/{proposal_id}",
    response_model=dict,
    summary="Get proposal by ID",
    description="Returns a specific proposal"
)
async def get_proposal(proposal_id: int):
    """
    Get a specific proposal by ID.
    
    - **proposal_id**: Proposal ID
    """
    proposal = proposal_service.get_proposal_by_id(proposal_id)
    if not proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "data": proposal
    }


@router.put(
    "/{proposal_id}",
    response_model=dict,
    summary="Update proposal",
    description="Updates an existing proposal"
)
async def update_proposal(proposal_id: int, proposal_update: ProposalUpdate):
    """
    Update a proposal.
    
    - **proposal_id**: Proposal ID
    - All fields are optional - only provided fields will be updated
    """
    updated_proposal = proposal_service.update_proposal(proposal_id, proposal_update)
    if not updated_proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal updated successfully",
        "data": updated_proposal
    }


@router.delete(
    "/{proposal_id}",
    response_model=dict,
    summary="Delete proposal",
    description="Deletes a proposal"
)
async def delete_proposal(proposal_id: int):
    """
    Delete a proposal.
    
    - **proposal_id**: Proposal ID
    """
    success = proposal_service.delete_proposal(proposal_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal deleted successfully"
    }


@router.patch(
    "/{proposal_id}/send",
    response_model=dict,
    summary="Send proposal",
    description="Marks proposal as sent to customer"
)
async def send_proposal(proposal_id: int):
    """
    Send proposal to customer (changes status to SENT).
    
    - **proposal_id**: Proposal ID
    
    Automatically records sent_at timestamp.
    """
    sent_proposal = proposal_service.send_proposal(proposal_id)
    if not sent_proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal sent successfully",
        "data": sent_proposal
    }


@router.patch(
    "/{proposal_id}/viewed",
    response_model=dict,
    summary="Mark proposal as viewed",
    description="Marks proposal as viewed by customer"
)
async def mark_as_viewed(proposal_id: int):
    """
    Mark proposal as viewed by customer (changes status to VIEWED).
    
    - **proposal_id**: Proposal ID
    
    Automatically records viewed_at timestamp.
    """
    viewed_proposal = proposal_service.mark_as_viewed(proposal_id)
    if not viewed_proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal marked as viewed",
        "data": viewed_proposal
    }


@router.patch(
    "/{proposal_id}/accept",
    response_model=dict,
    summary="Accept proposal",
    description="Marks proposal as accepted by customer"
)
async def accept_proposal(proposal_id: int):
    """
    Accept proposal (changes status to ACCEPTED).
    
    - **proposal_id**: Proposal ID
    
    Automatically records responded_at timestamp.
    """
    accepted_proposal = proposal_service.accept_proposal(proposal_id)
    if not accepted_proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal accepted!",
        "data": accepted_proposal
    }


@router.patch(
    "/{proposal_id}/reject",
    response_model=dict,
    summary="Reject proposal",
    description="Marks proposal as rejected by customer"
)
async def reject_proposal(proposal_id: int):
    """
    Reject proposal (changes status to REJECTED).
    
    - **proposal_id**: Proposal ID
    
    Automatically records responded_at timestamp.
    """
    rejected_proposal = proposal_service.reject_proposal(proposal_id)
    if not rejected_proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Proposal with ID {proposal_id} not found"
        )
    return {
        "success": True,
        "message": "Proposal rejected",
        "data": rejected_proposal
    }
