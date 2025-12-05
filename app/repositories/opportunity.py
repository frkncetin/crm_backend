"""Opportunity Repository - Data Access Layer"""
from typing import List, Optional
from datetime import datetime, date, timedelta
from app.models.opportunity import Opportunity, OpportunityStage, OpportunityPriority, Currency


class OpportunityRepository:
    """Satış Fırsatı Repository"""
    
    def __init__(self):
        self._opportunities: dict[int, Opportunity] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Test için örnek opportunity verileri"""
        fake_opportunities = [
            Opportunity(
                id=1,
                title="CRM Yazılımı Satışı - ABC Teknoloji",
                description="50 kullanıcı lisansı için kurumsal CRM çözümü",
                customer_id=1,
                customer_type="corporate",
                owner_id=1,
                estimated_value=150000.0,
                currency=Currency.TRY,
                probability=70,
                weighted_value=105000.0,
                product_service="CRM Software License",
                quantity=50,
                stage=OpportunityStage.NEGOTIATION,
                priority=OpportunityPriority.HIGH,
                expected_close_date=date.today() + timedelta(days=30),
                notes="Görüşmeler olumlu ilerliyor",
                tags="software,enterprise,crm",
                created_at=datetime.now() - timedelta(days=20)
            ),
            Opportunity(
                id=2,
                title="ERP Entegrasyonu - XYZ Finans",
                description="Mevcut ERP sistemi ile CRM entegrasyonu",
                customer_id=2,
                customer_type="corporate",
                owner_id=1,
                estimated_value=75000.0,
                currency=Currency.TRY,
                probability=85,
                weighted_value=63750.0,
                product_service="Integration Services",
                quantity=1,
                stage=OpportunityStage.DEMO,
                priority=OpportunityPriority.HIGH,
                expected_close_date=date.today() + timedelta(days=15),
                notes="Demo başarılı geçti, karar aşamasındalar",
                tags="integration,erp",
                created_at=datetime.now() - timedelta(days=25)
            ),
            Opportunity(
                id=3,
                title="Müşteri Destek Sistemi - Retail Plus",
                description="Müşteri hizmetleri için ticketing sistemi",
                customer_id=3,
                customer_type="individual",
                owner_id=2,
                estimated_value=45000.0,
                currency=Currency.TRY,
                probability=60,
                weighted_value=27000.0,
                product_service="Support Ticketing System",
                quantity=20,
                stage=OpportunityStage.PROPOSAL,
                priority=OpportunityPriority.MEDIUM,
                expected_close_date=date.today() + timedelta(days=45),
                notes="Teklif sunuldu, bütçe onayı bekleniyor",
                tags="support,ticketing",
                created_at=datetime.now() - timedelta(days=10)
            ),
            Opportunity(
                id=4,
                title="Mobil Uygulama Geliştirme - HealthMed",
                description="Hasta takip mobil uygulaması",
                customer_id=4,
                customer_type="corporate",
                owner_id=2,
                estimated_value=200000.0,
                currency=Currency.TRY,
                probability=40,
                weighted_value=80000.0,
                product_service="Mobile App Development",
                quantity=1,
                stage=OpportunityStage.QUALIFICATION,
                priority=OpportunityPriority.MEDIUM,
                expected_close_date=date.today() + timedelta(days=60),
                notes="İhtiyaç analizi yapılıyor",
                tags="mobile,healthcare",
                created_at=datetime.now() - timedelta(days=5)
            ),
            Opportunity(
                id=5,
                title="Bulut Depolama Hizmeti - Tech Corp",
                description="1TB bulut depolama ve backup çözümü",
                customer_id=1,
                customer_type="corporate",
                owner_id=1,
                estimated_value=30000.0,
                currency=Currency.TRY,
                probability=95,
                weighted_value=28500.0,
                product_service="Cloud Storage",
                quantity=1,
                stage=OpportunityStage.CONTRACT,
                priority=OpportunityPriority.CRITICAL,
                expected_close_date=date.today() + timedelta(days=7),
                notes="Sözleşme imza aşamasında",
                tags="cloud,storage",
                created_at=datetime.now() - timedelta(days=30)
            ),
            Opportunity(
                id=6,
                title="Veri Analiz Danışmanlığı - Food Corp",
                description="Satış verisi analiz ve raporlama danışmanlığı",
                customer_id=5,
                customer_type="corporate",
                owner_id=2,
                estimated_value=120000.0,
                currency=Currency.TRY,
                probability=50,
                weighted_value=60000.0,
                product_service="Consulting Services",
                quantity=1,
                stage=OpportunityStage.PROPOSAL,
                priority=OpportunityPriority.HIGH,
                expected_close_date=date.today() + timedelta(days=40),
                notes="Rekabet var, rakip teklifler değerlendiriliyor",
                tags="consulting,analytics",
                created_at=datetime.now() - timedelta(days=15)
            )
        ]
        
        for opp in fake_opportunities:
            self._opportunities[opp.id] = opp
            if opp.id >= self._next_id:
                self._next_id = opp.id + 1
    
    def create(self, opportunity: Opportunity) -> Opportunity:
        """Yeni opportunity oluştur"""
        opportunity.id = self._next_id
        opportunity.created_at = datetime.now()
        opportunity.weighted_value = opportunity.estimated_value * (opportunity.probability / 100)
        self._opportunities[self._next_id] = opportunity
        self._next_id += 1
        return opportunity
    
    def get_all(self) -> List[Opportunity]:
        """Tüm opportunityleri getir"""
        return list(self._opportunities.values())
    
    def get_by_id(self, opportunity_id: int) -> Optional[Opportunity]:
        """ID'ye göre opportunity getir"""
        return self._opportunities.get(opportunity_id)
    
    def get_by_customer(self, customer_id: int, customer_type: str) -> List[Opportunity]:
        """Müşteriye göre opportunityleri getir"""
        return [
            opp for opp in self._opportunities.values()
            if opp.customer_id == customer_id and opp.customer_type == customer_type
        ]
    
    def get_by_stage(self, stage: OpportunityStage) -> List[Opportunity]:
        """Aşamaya göre opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if opp.stage == stage]
    
    def get_by_owner(self, owner_id: int) -> List[Opportunity]:
        """Sahibe göre opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if opp.owner_id == owner_id]
    
    def get_by_priority(self, priority: OpportunityPriority) -> List[Opportunity]:
        """Önceliğe göre opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if opp.priority == priority]
    
    def get_won_opportunities(self) -> List[Opportunity]:
        """Kazanılmış opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if opp.is_won]
    
    def get_lost_opportunities(self) -> List[Opportunity]:
        """Kaybedilmiş opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if opp.is_lost]
    
    def get_open_opportunities(self) -> List[Opportunity]:
        """Açık (won/lost olmayan) opportunityleri getir"""
        return [opp for opp in self._opportunities.values() if not opp.is_won and not opp.is_lost]
    
    def get_pipeline_value(self) -> float:
        """Pipeline toplam değeri"""
        return sum(opp.estimated_value for opp in self.get_open_opportunities())
    
    def get_weighted_pipeline_value(self) -> float:
        """Pipeline ağırlıklı toplam değeri"""
        return sum(opp.weighted_value for opp in self.get_open_opportunities())
    
    def update(self, opportunity_id: int, opportunity: Opportunity) -> Optional[Opportunity]:
        """Opportunity güncelle"""
        if opportunity_id not in self._opportunities:
            return None
        opportunity.updated_at = datetime.now()
        opportunity.weighted_value = opportunity.estimated_value * (opportunity.probability / 100)
        self._opportunities[opportunity_id] = opportunity
        return opportunity
    
    def delete(self, opportunity_id: int) -> bool:
        """Opportunity sil"""
        if opportunity_id in self._opportunities:
            del self._opportunities[opportunity_id]
            return True
        return False
    
    def set_stage(self, opportunity_id: int, stage: OpportunityStage) -> Optional[Opportunity]:
        """Opportunity aşamasını güncelle"""
        opp = self._opportunities.get(opportunity_id)
        if not opp:
            return None
        opp.stage = stage
        opp.updated_at = datetime.now()
        return opp
    
    def mark_as_won(self, opportunity_id: int) -> Optional[Opportunity]:
        """Opportunity'yi kazanıldı olarak işaretle"""
        opp = self._opportunities.get(opportunity_id)
        if not opp:
            return None
        opp.is_won = True
        opp.is_lost = False
        opp.stage = OpportunityStage.CLOSED_WON
        opp.actual_close_date = date.today()
        opp.probability = 100
        opp.weighted_value = opp.estimated_value
        opp.updated_at = datetime.now()
        return opp
    
    def mark_as_lost(self, opportunity_id: int, reason: Optional[str] = None) -> Optional[Opportunity]:
        """Opportunity'yi kaybedildi olarak işaretle"""
        opp = self._opportunities.get(opportunity_id)
        if not opp:
            return None
        opp.is_won = False
        opp.is_lost = True
        opp.lost_reason = reason
        opp.stage = OpportunityStage.CLOSED_LOST
        opp.actual_close_date = date.today()
        opp.probability = 0
        opp.weighted_value = 0.0
        opp.updated_at = datetime.now()
        return opp
    
    def count(self) -> int:
        """Toplam opportunity sayısı"""
        return len(self._opportunities)
    
    def count_by_stage(self, stage: OpportunityStage) -> int:
        """Aşamaya göre opportunity sayısı"""
        return len(self.get_by_stage(stage))


# Singleton instance
opportunity_repository = OpportunityRepository()
