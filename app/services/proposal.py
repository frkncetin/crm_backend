"""Proposal Service - Business Logic Layer"""
from typing import List, Optional
from datetime import datetime, date
from fastapi import HTTPException, status
from app.models.proposal import Proposal, ProposalStatus
from app.schemas.proposal import ProposalCreate, ProposalUpdate, ProposalResponse
from app.repositories.proposal import proposal_repository
from app.repositories.opportunity import opportunity_repository


class ProposalService:
    """Proposal İş Mantığı Katmanı"""
    
    def __init__(self):
        self.repository = proposal_repository
    
    def create_proposal(self, proposal_data: ProposalCreate) -> ProposalResponse:
        """Yeni proposal oluştur"""
        
        # Opportunity kontrolü
        opportunity = opportunity_repository.get_by_id(proposal_data.opportunity_id)
        if not opportunity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Opportunity bulunamadı (ID: {proposal_data.opportunity_id})"
            )
        
        # Proposal oluştur
        proposal = Proposal(
            id=None,
            opportunity_id=proposal_data.opportunity_id,
            title=proposal_data.title,
            description=proposal_data.description,
            amount=proposal_data.amount,
            currency=proposal_data.currency,
            discount_percentage=proposal_data.discount_percentage,
            discount_amount=proposal_data.discount_amount,
            final_amount=0.0,  # Repository'de hesaplanacak
            valid_from=proposal_data.valid_from,
            valid_until=proposal_data.valid_until,
            document_url=proposal_data.document_url,
            document_name=proposal_data.document_name,
            status=ProposalStatus.DRAFT,
            terms_and_conditions=proposal_data.terms_and_conditions,
            notes=proposal_data.notes,
            created_by=proposal_data.created_by
        )
        
        created_proposal = self.repository.create(proposal)
        return self._to_response(created_proposal)
    
    def get_all_proposals(self) -> List[ProposalResponse]:
        """Tüm proposalları listele"""
        proposals = self.repository.get_all()
        return [self._to_response(p) for p in proposals]
    
    def get_proposal_by_id(self, proposal_id: int) -> Optional[ProposalResponse]:
        """ID'ye göre proposal getir"""
        proposal = self.repository.get_by_id(proposal_id)
        if not proposal:
            return None
        return self._to_response(proposal)
    
    def get_proposals_by_opportunity(self, opportunity_id: int) -> List[ProposalResponse]:
        """Opportunity'ye göre proposalları getir"""
        proposals = self.repository.get_by_opportunity(opportunity_id)
        return [self._to_response(p) for p in proposals]
    
    def get_proposals_by_status(self, status: ProposalStatus) -> List[ProposalResponse]:
        """Duruma göre proposalları getir"""
        proposals = self.repository.get_by_status(status)
        return [self._to_response(p) for p in proposals]
    
    def update_proposal(self, proposal_id: int, proposal_data: ProposalUpdate) -> Optional[ProposalResponse]:
        """Proposal güncelle"""
        existing_proposal = self.repository.get_by_id(proposal_id)
        if not existing_proposal:
            return None
        
        # Güncellenmiş proposal oluştur
        updated_proposal = Proposal(
            id=proposal_id,
            opportunity_id=existing_proposal.opportunity_id,
            title=proposal_data.title if proposal_data.title else existing_proposal.title,
            description=proposal_data.description if proposal_data.description else existing_proposal.description,
            amount=proposal_data.amount if proposal_data.amount else existing_proposal.amount,
            currency=proposal_data.currency if proposal_data.currency else existing_proposal.currency,
            discount_percentage=proposal_data.discount_percentage if proposal_data.discount_percentage is not None else existing_proposal.discount_percentage,
            discount_amount=proposal_data.discount_amount if proposal_data.discount_amount is not None else existing_proposal.discount_amount,
            final_amount=0.0,  # Repository'de hesaplanacak
            valid_from=proposal_data.valid_from if proposal_data.valid_from else existing_proposal.valid_from,
            valid_until=proposal_data.valid_until if proposal_data.valid_until else existing_proposal.valid_until,
            document_url=proposal_data.document_url if proposal_data.document_url else existing_proposal.document_url,
            document_name=proposal_data.document_name if proposal_data.document_name else existing_proposal.document_name,
            status=proposal_data.status if proposal_data.status else existing_proposal.status,
            terms_and_conditions=proposal_data.terms_and_conditions if proposal_data.terms_and_conditions else existing_proposal.terms_and_conditions,
            notes=proposal_data.notes if proposal_data.notes else existing_proposal.notes,
            created_by=existing_proposal.created_by,
            created_at=existing_proposal.created_at,
            sent_at=existing_proposal.sent_at,
            viewed_at=existing_proposal.viewed_at,
            responded_at=existing_proposal.responded_at
        )
        
        self.repository.update(proposal_id, updated_proposal)
        return self._to_response(updated_proposal)
    
    def delete_proposal(self, proposal_id: int) -> bool:
        """Proposal sil"""
        return self.repository.delete(proposal_id)
    
    def send_proposal(self, proposal_id: int) -> Optional[ProposalResponse]:
        """Proposal'ı gönder (SENT durumuna al)"""
        proposal = self.repository.set_status(proposal_id, ProposalStatus.SENT)
        if not proposal:
            return None
        return self._to_response(proposal)
    
    def mark_as_viewed(self, proposal_id: int) -> Optional[ProposalResponse]:
        """Proposal'ı görüldü olarak işaretle"""
        proposal = self.repository.set_status(proposal_id, ProposalStatus.VIEWED)
        if not proposal:
            return None
        return self._to_response(proposal)
    
    def accept_proposal(self, proposal_id: int) -> Optional[ProposalResponse]:
        """Proposal'ı kabul et"""
        proposal = self.repository.set_status(proposal_id, ProposalStatus.ACCEPTED)
        if not proposal:
            return None
        return self._to_response(proposal)
    
    def reject_proposal(self, proposal_id: int) -> Optional[ProposalResponse]:
        """Proposal'ı reddet"""
        proposal = self.repository.set_status(proposal_id, ProposalStatus.REJECTED)
        if not proposal:
            return None
        return self._to_response(proposal)
    
    def _to_response(self, proposal: Proposal) -> ProposalResponse:
        """Model'i Response Schema'ya dönüştür"""
        return ProposalResponse(
            id=proposal.id,
            opportunity_id=proposal.opportunity_id,
            title=proposal.title,
            description=proposal.description,
            amount=proposal.amount,
            currency=proposal.currency,
            discount_percentage=proposal.discount_percentage,
            discount_amount=proposal.discount_amount,
            final_amount=proposal.final_amount,
            valid_from=proposal.valid_from,
            valid_until=proposal.valid_until,
            document_url=proposal.document_url,
            document_name=proposal.document_name,
            status=proposal.status,
            terms_and_conditions=proposal.terms_and_conditions,
            notes=proposal.notes,
            created_by=proposal.created_by,
            created_at=proposal.created_at.isoformat(),
            updated_at=proposal.updated_at.isoformat() if proposal.updated_at else None,
            sent_at=proposal.sent_at.isoformat() if proposal.sent_at else None,
            viewed_at=proposal.viewed_at.isoformat() if proposal.viewed_at else None,
            responded_at=proposal.responded_at.isoformat() if proposal.responded_at else None
        )


# Singleton instance
proposal_service = ProposalService()
