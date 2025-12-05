"""Opportunity Service - Business Logic Layer"""
from typing import List, Optional
from datetime import datetime, date, timedelta
from fastapi import HTTPException, status
from app.models.opportunity import Opportunity, OpportunityStage, OpportunityPriority, Currency
from app.schemas.opportunity import (
    OpportunityCreate, OpportunityUpdate, OpportunityResponse,
    CustomerInfo, OwnerInfo, PipelineStageStats, PipelineResponse, ForecastResponse
)
from app.repositories.opportunity import opportunity_repository
from app.repositories.customer import customer_repository
from app.repositories.corporate_customer import corporate_customer_repository
from app.repositories.account_manager import account_manager_repository


class OpportunityService:
    """Opportunity İş Mantığı Katmanı"""
    
    def __init__(self):
        self.repository = opportunity_repository
    
    def create_opportunity(self, opp_data: OpportunityCreate) -> OpportunityResponse:
        """Yeni opportunity oluştur"""
        
        # Müşteri kontrolü
        if opp_data.customer_type == "individual":
            customer = customer_repository.get_by_id(opp_data.customer_id)
            if not customer:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Bireysel müşteri bulunamadı (ID: {opp_data.customer_id})"
                )
        elif opp_data.customer_type == "corporate":
            customer = corporate_customer_repository.get_by_id(opp_data.customer_id)
            if not customer:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Kurumsal müşteri bulunamadı (ID: {opp_data.customer_id})"
                )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Geçersiz müşteri tipi"
            )
        
        # Owner kontrolü (varsa)
        if opp_data.owner_id:
            owner = account_manager_repository.get_by_id(opp_data.owner_id)
            if not owner:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Owner bulunamadı (ID: {opp_data.owner_id})"
                )
        
        # Opportunity oluştur
        opportunity = Opportunity(
            id=None,
            title=opp_data.title,
            description=opp_data.description,
            customer_id=opp_data.customer_id,
            customer_type=opp_data.customer_type,
            owner_id=opp_data.owner_id,
            estimated_value=opp_data.estimated_value,
            currency=opp_data.currency,
            probability=opp_data.probability,
            product_service=opp_data.product_service,
            quantity=opp_data.quantity,
            stage=OpportunityStage.QUALIFICATION,
            priority=opp_data.priority,
            expected_close_date=opp_data.expected_close_date,
            notes=opp_data.notes,
            tags=opp_data.tags
        )
        
        created_opp = self.repository.create(opportunity)
        return self._to_response(created_opp)
    
    def get_all_opportunities(self) -> List[OpportunityResponse]:
        """Tüm opportunityleri listele"""
        opportunities = self.repository.get_all()
        return [self._to_response(opp) for opp in opportunities]
    
    def get_opportunity_by_id(self, opportunity_id: int) -> Optional[OpportunityResponse]:
        """ID'ye göre opportunity getir"""
        opp = self.repository.get_by_id(opportunity_id)
        if not opp:
            return None
        return self._to_response(opp)
    
    def get_opportunities_by_customer(self, customer_id: int, customer_type: str) -> List[OpportunityResponse]:
        """Müşteriye göre opportunityleri getir"""
        opportunities = self.repository.get_by_customer(customer_id, customer_type)
        return [self._to_response(opp) for opp in opportunities]
    
    def get_opportunities_by_stage(self, stage: OpportunityStage) -> List[OpportunityResponse]:
        """Aşamaya göre opportunityleri getir"""
        opportunities = self.repository.get_by_stage(stage)
        return [self._to_response(opp) for opp in opportunities]
    
    def get_opportunities_by_owner(self, owner_id: int) -> List[OpportunityResponse]:
        """Sahibe göre opportunityleri getir"""
        opportunities = self.repository.get_by_owner(owner_id)
        return [self._to_response(opp) for opp in opportunities]
    
    def get_open_opportunities(self) -> List[OpportunityResponse]:
        """Açık opportunityleri getir"""
        opportunities = self.repository.get_open_opportunities()
        return [self._to_response(opp) for opp in opportunities]
    
    def update_opportunity(self, opportunity_id: int, opp_data: OpportunityUpdate) -> Optional[OpportunityResponse]:
        """Opportunity güncelle"""
        existing_opp = self.repository.get_by_id(opportunity_id)
        if not existing_opp:
            return None
        
        # Owner güncelleniyorsa kontrol et
        if opp_data.owner_id:
            owner = account_manager_repository.get_by_id(opp_data.owner_id)
            if not owner:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Owner bulunamadı (ID: {opp_data.owner_id})"
                )
        
        # Güncellenmiş opportunity oluştur
        updated_opp = Opportunity(
            id=opportunity_id,
            title=opp_data.title if opp_data.title else existing_opp.title,
            description=opp_data.description if opp_data.description else existing_opp.description,
            customer_id=existing_opp.customer_id,
            customer_type=existing_opp.customer_type,
            owner_id=opp_data.owner_id if opp_data.owner_id else existing_opp.owner_id,
            estimated_value=opp_data.estimated_value if opp_data.estimated_value else existing_opp.estimated_value,
            currency=opp_data.currency if opp_data.currency else existing_opp.currency,
            probability=opp_data.probability if opp_data.probability is not None else existing_opp.probability,
            product_service=opp_data.product_service if opp_data.product_service else existing_opp.product_service,
            quantity=opp_data.quantity if opp_data.quantity else existing_opp.quantity,
            stage=opp_data.stage if opp_data.stage else existing_opp.stage,
            priority=opp_data.priority if opp_data.priority else existing_opp.priority,
            expected_close_date=opp_data.expected_close_date if opp_data.expected_close_date else existing_opp.expected_close_date,
            actual_close_date=existing_opp.actual_close_date,
            is_won=existing_opp.is_won,
            is_lost=existing_opp.is_lost,
            lost_reason=existing_opp.lost_reason,
            notes=opp_data.notes if opp_data.notes else existing_opp.notes,
            tags=opp_data.tags if opp_data.tags else existing_opp.tags,
            created_at=existing_opp.created_at
        )
        
        self.repository.update(opportunity_id, updated_opp)
        return self._to_response(updated_opp)
    
    def delete_opportunity(self, opportunity_id: int) -> bool:
        """Opportunity sil"""
        return self.repository.delete(opportunity_id)
    
    def update_stage(self, opportunity_id: int, stage: OpportunityStage) -> Optional[OpportunityResponse]:
        """Opportunity aşamasını güncelle"""
        opp = self.repository.set_stage(opportunity_id, stage)
        if not opp:
            return None
        
        # Aşamaya göre probability güncelle
        stage_probabilities = {
            OpportunityStage.QUALIFICATION: 20,
            OpportunityStage.PROPOSAL: 40,
            OpportunityStage.NEGOTIATION: 60,
            OpportunityStage.DEMO: 70,
            OpportunityStage.CONTRACT: 90,
            OpportunityStage.CLOSED_WON: 100,
            OpportunityStage.CLOSED_LOST: 0
        }
        
        new_probability = stage_probabilities.get(stage, opp.probability)
        opp.probability = new_probability
        opp.weighted_value = opp.estimated_value * (new_probability / 100)
        
        return self._to_response(opp)
    
    def mark_as_won(self, opportunity_id: int) -> Optional[OpportunityResponse]:
        """Opportunity'yi kazanıldı olarak işaretle"""
        opp = self.repository.mark_as_won(opportunity_id)
        if not opp:
            return None
        return self._to_response(opp)
    
    def mark_as_lost(self, opportunity_id: int, reason: Optional[str] = None) -> Optional[OpportunityResponse]:
        """Opportunity'yi kaybedildi olarak işaretle"""
        opp = self.repository.mark_as_lost(opportunity_id, reason)
        if not opp:
            return None
        return self._to_response(opp)
    
    def get_pipeline(self) -> PipelineResponse:
        """Pipeline istatistiklerini getir"""
        open_opps = self.repository.get_open_opportunities()
        
        # Aşamalara göre grupla
        stage_stats = {}
        for stage in OpportunityStage:
            if stage in [OpportunityStage.CLOSED_WON, OpportunityStage.CLOSED_LOST]:
                continue
            
            stage_opps = [opp for opp in open_opps if opp.stage == stage]
            count = len(stage_opps)
            total_value = sum(opp.estimated_value for opp in stage_opps)
            weighted_value = sum(opp.weighted_value for opp in stage_opps)
            avg_probability = sum(opp.probability for opp in stage_opps) / count if count > 0 else 0
            
            stage_stats[stage] = PipelineStageStats(
                stage=stage,
                count=count,
                total_value=total_value,
                weighted_value=weighted_value,
                avg_probability=avg_probability
            )
        
        total_value = sum(opp.estimated_value for opp in open_opps)
        total_weighted_value = sum(opp.weighted_value for opp in open_opps)
        
        return PipelineResponse(
            total_opportunities=len(open_opps),
            total_value=total_value,
            total_weighted_value=total_weighted_value,
            stages=list(stage_stats.values())
        )
    
    def get_forecast(self, period: str = "current_month") -> ForecastResponse:
        """Satış tahmini oluştur"""
        open_opps = self.repository.get_open_opportunities()
        
        # Period filtresi (basit implementasyon)
        if period == "current_month":
            period_label = "Bu Ay"
            end_date = date.today().replace(day=1) + timedelta(days=32)
            end_date = end_date.replace(day=1) - timedelta(days=1)
        elif period == "next_month":
            period_label = "Gelecek Ay"
            today = date.today()
            end_date = (today.replace(day=1) + timedelta(days=32)).replace(day=1) + timedelta(days=32)
            end_date = end_date.replace(day=1) - timedelta(days=1)
        elif period == "quarter":
            period_label = "Bu Çeyrek"
            end_date = date.today() + timedelta(days=90)
        else:
            period_label = "Tüm"
            end_date = date(2099, 12, 31)
        
        # Period içindeki opportunityler
        period_opps = [
            opp for opp in open_opps
            if opp.expected_close_date <= end_date
        ]
        
        total_expected_value = sum(opp.estimated_value for opp in period_opps)
        total_weighted_value = sum(opp.weighted_value for opp in period_opps)
        expected_wins = len([opp for opp in period_opps if opp.probability >= 70])
        avg_probability = sum(opp.probability for opp in period_opps) / len(period_opps) if period_opps else 0
        
        # Aşamalara göre sayı
        opps_by_stage = {}
        for stage in OpportunityStage:
            count = len([opp for opp in period_opps if opp.stage == stage])
            opps_by_stage[stage.value] = count
        
        return ForecastResponse(
            period=period_label,
            total_expected_value=total_expected_value,
            total_weighted_value=total_weighted_value,
            expected_wins=expected_wins,
            win_probability_avg=avg_probability,
            opportunities_by_stage=opps_by_stage
        )
    
    def _to_response(self, opp: Opportunity) -> OpportunityResponse:
        """Model'i Response Schema'ya dönüştür"""
        # Müşteri bilgisini getir
        customer_info = None
        if opp.customer_type == "individual":
            customer = customer_repository.get_by_id(opp.customer_id)
            if customer:
                customer_info = CustomerInfo(
                    id=customer.id,
                    name=f"{customer.first_name} {customer.last_name}",
                    email=customer.email,
                    customer_type="individual"
                )
        elif opp.customer_type == "corporate":
            customer = corporate_customer_repository.get_by_id(opp.customer_id)
            if customer:
                customer_info = CustomerInfo(
                    id=customer.id,
                    name=customer.company_name,
                    email=customer.email,
                    customer_type="corporate"
                )
        
        # Owner bilgisini getir
        owner_info = None
        if opp.owner_id:
            owner = account_manager_repository.get_by_id(opp.owner_id)
            if owner:
                owner_info = OwnerInfo(
                    id=owner.id,
                    first_name=owner.first_name,
                    last_name=owner.last_name,
                    full_name=f"{owner.first_name} {owner.last_name}"
                )
        
        return OpportunityResponse(
            id=opp.id,
            title=opp.title,
            description=opp.description,
            customer_id=opp.customer_id,
            customer_type=opp.customer_type,
            customer=customer_info,
            owner_id=opp.owner_id,
            owner=owner_info,
            estimated_value=opp.estimated_value,
            currency=opp.currency,
            probability=opp.probability,
            weighted_value=opp.weighted_value,
            product_service=opp.product_service,
            quantity=opp.quantity,
            stage=opp.stage,
            priority=opp.priority,
            expected_close_date=opp.expected_close_date,
            actual_close_date=opp.actual_close_date,
            is_won=opp.is_won,
            is_lost=opp.is_lost,
            lost_reason=opp.lost_reason,
            notes=opp.notes,
            tags=opp.tags,
            created_at=opp.created_at.isoformat(),
            updated_at=opp.updated_at.isoformat() if opp.updated_at else None
        )


# Singleton instance
opportunity_service = OpportunityService()
