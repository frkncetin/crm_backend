"""Proposal Repository - Data Access Layer"""
from typing import List, Optional
from datetime import datetime, date, timedelta
from app.models.proposal import Proposal, ProposalStatus


class ProposalRepository:
    """Teklif Repository"""
    
    def __init__(self):
        self._proposals: dict[int, Proposal] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Test için örnek proposal verileri"""
        fake_proposals = [
            Proposal(
                id=1,
                opportunity_id=1,
                title="CRM Yazılımı Teklifi - ABC Teknoloji",
                description="50 kullanıcı lisansı, 1 yıl destek dahil",
                amount=150000.0,
                currency="TRY",
                discount_percentage=10.0,
                discount_amount=15000.0,
                final_amount=135000.0,
                valid_from=date.today() - timedelta(days=10),
                valid_until=date.today() + timedelta(days=20),
                document_url="/documents/proposals/proposal_001.pdf",
                document_name="ABC_Teknoloji_CRM_Teklif.pdf",
                status=ProposalStatus.SENT,
                terms_and_conditions="Ödeme: 30 gün içinde, Kurulum: 2 hafta",
                notes="İlk teklif",
                created_by=1,
                created_at=datetime.now() - timedelta(days=10),
                sent_at=datetime.now() - timedelta(days=9)
            ),
            Proposal(
                id=2,
                opportunity_id=2,
                title="ERP Entegrasyon Teklifi - XYZ Finans",
                description="SAP entegrasyonu ve veri migrasyonu",
                amount=75000.0,
                currency="TRY",
                discount_percentage=5.0,
                discount_amount=3750.0,
                final_amount=71250.0,
                valid_from=date.today() - timedelta(days=5),
                valid_until=date.today() + timedelta(days=25),
                document_url="/documents/proposals/proposal_002.pdf",
                document_name="XYZ_Finans_ERP_Entegrasyon.pdf",
                status=ProposalStatus.VIEWED,
                terms_and_conditions="Ödeme: 2 taksit, Süre: 3 ay",
                notes="Demo sonrası revize edildi",
                created_by=1,
                created_at=datetime.now() - timedelta(days=5),
                sent_at=datetime.now() - timedelta(days=4),
                viewed_at=datetime.now() - timedelta(days=2)
            ),
            Proposal(
                id=3,
                opportunity_id=3,
                title="Ticketing Sistemi Teklifi - Retail Plus",
                description="20 agent lisansı, email entegrasyonu",
                amount=45000.0,
                currency="TRY",
                discount_percentage=0.0,
                discount_amount=0.0,
                final_amount=45000.0,
                valid_from=date.today() - timedelta(days=3),
                valid_until=date.today() + timedelta(days=27),
                document_url="/documents/proposals/proposal_003.pdf",
                document_name="Retail_Plus_Ticketing.pdf",
                status=ProposalStatus.DRAFT,
                terms_and_conditions="Ödeme: Peşin, Kurulum: 1 hafta",
                notes="Müşteri geri dönüşü bekleniyor",
                created_by=2,
                created_at=datetime.now() - timedelta(days=3)
            )
        ]
        
        for proposal in fake_proposals:
            self._proposals[proposal.id] = proposal
            if proposal.id >= self._next_id:
                self._next_id = proposal.id + 1
    
    def create(self, proposal: Proposal) -> Proposal:
        """Yeni proposal oluştur"""
        proposal.id = self._next_id
        proposal.created_at = datetime.now()
        
        # İndirim hesapla
        if proposal.discount_percentage and proposal.discount_percentage > 0:
            proposal.discount_amount = proposal.amount * (proposal.discount_percentage / 100)
        
        proposal.final_amount = proposal.amount - (proposal.discount_amount or 0.0)
        
        self._proposals[self._next_id] = proposal
        self._next_id += 1
        return proposal
    
    def get_all(self) -> List[Proposal]:
        """Tüm proposalları getir"""
        return list(self._proposals.values())
    
    def get_by_id(self, proposal_id: int) -> Optional[Proposal]:
        """ID'ye göre proposal getir"""
        return self._proposals.get(proposal_id)
    
    def get_by_opportunity(self, opportunity_id: int) -> List[Proposal]:
        """Opportunity'ye göre proposalları getir"""
        return [p for p in self._proposals.values() if p.opportunity_id == opportunity_id]
    
    def get_by_status(self, status: ProposalStatus) -> List[Proposal]:
        """Duruma göre proposalları getir"""
        return [p for p in self._proposals.values() if p.status == status]
    
    def get_by_created_by(self, created_by: int) -> List[Proposal]:
        """Oluşturana göre proposalları getir"""
        return [p for p in self._proposals.values() if p.created_by == created_by]
    
    def update(self, proposal_id: int, proposal: Proposal) -> Optional[Proposal]:
        """Proposal güncelle"""
        if proposal_id not in self._proposals:
            return None
        
        proposal.updated_at = datetime.now()
        
        # İndirim hesapla
        if proposal.discount_percentage and proposal.discount_percentage > 0:
            proposal.discount_amount = proposal.amount * (proposal.discount_percentage / 100)
        
        proposal.final_amount = proposal.amount - (proposal.discount_amount or 0.0)
        
        self._proposals[proposal_id] = proposal
        return proposal
    
    def delete(self, proposal_id: int) -> bool:
        """Proposal sil"""
        if proposal_id in self._proposals:
            del self._proposals[proposal_id]
            return True
        return False
    
    def set_status(self, proposal_id: int, status: ProposalStatus) -> Optional[Proposal]:
        """Proposal durumunu güncelle"""
        proposal = self._proposals.get(proposal_id)
        if not proposal:
            return None
        
        proposal.status = status
        proposal.updated_at = datetime.now()
        
        # Durum değişikliklerine göre tarih güncelle
        if status == ProposalStatus.SENT and not proposal.sent_at:
            proposal.sent_at = datetime.now()
        elif status == ProposalStatus.VIEWED and not proposal.viewed_at:
            proposal.viewed_at = datetime.now()
        elif status in [ProposalStatus.ACCEPTED, ProposalStatus.REJECTED] and not proposal.responded_at:
            proposal.responded_at = datetime.now()
        
        return proposal
    
    def count(self) -> int:
        """Toplam proposal sayısı"""
        return len(self._proposals)


# Singleton instance
proposal_repository = ProposalRepository()
