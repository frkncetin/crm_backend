"""Lead Repository - Data Access Layer"""
from typing import List, Optional
from datetime import datetime, timedelta
from app.models.lead import Lead, LeadSource, LeadStatus, LeadScore


class LeadRepository:
    """Potansiyel Müşteri Repository"""
    
    def __init__(self):
        self._leads: dict[int, Lead] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Test için örnek lead verileri"""
        fake_leads = [
            Lead(
                id=1,
                first_name="Mehmet",
                last_name="Kaya",
                email="mehmet.kaya@techcorp.com",
                phone="+90 532 111 2233",
                company_name="Tech Corp Ltd.",
                job_title="CTO",
                source=LeadSource.WEB,
                status=LeadStatus.NEW,
                description="Web sitesinden demo talebi - Kurumsal CRM çözümü",
                first_contact_date=datetime.now() - timedelta(days=2),
                score=65,
                score_category=LeadScore.HOT,
                owner_id=1,
                created_at=datetime.now() - timedelta(days=2)
            ),
            Lead(
                id=2,
                first_name="Ayşe",
                last_name="Demir",
                email="ayse.demir@retailplus.com",
                phone="+90 533 222 3344",
                company_name="Retail Plus A.Ş.",
                job_title="İşletme Müdürü",
                source=LeadSource.REFERRAL,
                status=LeadStatus.CONTACTED,
                description="Mevcut müşteri referansı - Satış yönetim sistemi",
                first_contact_date=datetime.now() - timedelta(days=5),
                score=80,
                score_category=LeadScore.VERY_HOT,
                owner_id=1,
                created_at=datetime.now() - timedelta(days=5)
            ),
            Lead(
                id=3,
                first_name="Can",
                last_name="Yılmaz",
                email="can.yilmaz@healthmed.com",
                phone="+90 534 333 4455",
                company_name="HealthMed Klinik",
                job_title="Kurucu Ortak",
                source=LeadSource.CAMPAIGN,
                status=LeadStatus.QUALIFIED,
                description="E-posta kampanyası - Hasta takip sistemi",
                first_contact_date=datetime.now() - timedelta(days=10),
                score=90,
                score_category=LeadScore.VERY_HOT,
                owner_id=2,
                created_at=datetime.now() - timedelta(days=10)
            ),
            Lead(
                id=4,
                first_name="Zeynep",
                last_name="Arslan",
                email="zeynep.arslan@example.com",
                phone="+90 535 444 5566",
                company_name=None,
                job_title="Freelance Consultant",
                source=LeadSource.SOCIAL_MEDIA,
                status=LeadStatus.NEW,
                description="LinkedIn üzerinden iletişim",
                first_contact_date=datetime.now() - timedelta(days=1),
                score=30,
                score_category=LeadScore.WARM,
                owner_id=None,
                created_at=datetime.now() - timedelta(days=1)
            ),
            Lead(
                id=5,
                first_name="Ahmet",
                last_name="Şahin",
                email="ahmet.sahin@construction.com",
                phone="+90 536 555 6677",
                company_name="Şahin İnşaat",
                job_title="Genel Müdür",
                source=LeadSource.EVENT,
                status=LeadStatus.CONTACTED,
                description="Teknoloji fuarında görüşme - Proje yönetim yazılımı",
                first_contact_date=datetime.now() - timedelta(days=7),
                score=55,
                score_category=LeadScore.HOT,
                owner_id=2,
                created_at=datetime.now() - timedelta(days=7)
            ),
            Lead(
                id=6,
                first_name="Elif",
                last_name="Öztürk",
                email="elif.ozturk@foodcorp.com",
                phone="+90 537 666 7788",
                company_name="Food Corp",
                job_title="Satış Direktörü",
                source=LeadSource.COLD_CALL,
                status=LeadStatus.UNQUALIFIED,
                description="Soğuk arama - Bütçe yetersiz",
                first_contact_date=datetime.now() - timedelta(days=15),
                score=15,
                score_category=LeadScore.COLD,
                owner_id=1,
                created_at=datetime.now() - timedelta(days=15)
            )
        ]
        
        for lead in fake_leads:
            self._leads[lead.id] = lead
            if lead.id >= self._next_id:
                self._next_id = lead.id + 1
    
    def create(self, lead: Lead) -> Lead:
        """Yeni lead oluştur"""
        lead.id = self._next_id
        lead.created_at = datetime.now()
        self._leads[self._next_id] = lead
        self._next_id += 1
        return lead
    
    def get_all(self) -> List[Lead]:
        """Tüm leadleri getir"""
        return list(self._leads.values())
    
    def get_by_id(self, lead_id: int) -> Optional[Lead]:
        """ID'ye göre lead getir"""
        return self._leads.get(lead_id)
    
    def get_by_email(self, email: str) -> Optional[Lead]:
        """Email'e göre lead getir"""
        for lead in self._leads.values():
            if lead.email == email:
                return lead
        return None
    
    def get_by_source(self, source: LeadSource) -> List[Lead]:
        """Kaynağa göre leadleri getir"""
        return [lead for lead in self._leads.values() if lead.source == source]
    
    def get_by_status(self, status: LeadStatus) -> List[Lead]:
        """Duruma göre leadleri getir"""
        return [lead for lead in self._leads.values() if lead.status == status]
    
    def get_by_score_category(self, score_category: LeadScore) -> List[Lead]:
        """Puan kategorisine göre leadleri getir"""
        return [lead for lead in self._leads.values() if lead.score_category == score_category]
    
    def get_by_owner(self, owner_id: int) -> List[Lead]:
        """Sahibe göre leadleri getir"""
        return [lead for lead in self._leads.values() if lead.owner_id == owner_id]
    
    def get_unassigned_leads(self) -> List[Lead]:
        """Atanmamış leadleri getir"""
        return [lead for lead in self._leads.values() if lead.owner_id is None]
    
    def get_qualified_leads(self) -> List[Lead]:
        """Kalifiye edilmiş leadleri getir"""
        return [lead for lead in self._leads.values() if lead.status == LeadStatus.QUALIFIED]
    
    def get_converted_leads(self) -> List[Lead]:
        """Müşteriye dönüşmüş leadleri getir"""
        return [lead for lead in self._leads.values() if lead.status == LeadStatus.CONVERTED]
    
    def update(self, lead_id: int, lead: Lead) -> Optional[Lead]:
        """Lead güncelle"""
        if lead_id not in self._leads:
            return None
        lead.updated_at = datetime.now()
        self._leads[lead_id] = lead
        return lead
    
    def delete(self, lead_id: int) -> bool:
        """Lead sil"""
        if lead_id in self._leads:
            del self._leads[lead_id]
            return True
        return False
    
    def set_status(self, lead_id: int, status: LeadStatus) -> Optional[Lead]:
        """Lead durumunu güncelle"""
        lead = self._leads.get(lead_id)
        if not lead:
            return None
        lead.status = status
        lead.updated_at = datetime.now()
        return lead
    
    def assign_owner(self, lead_id: int, owner_id: int) -> Optional[Lead]:
        """Lead'e sahip ata"""
        lead = self._leads.get(lead_id)
        if not lead:
            return None
        lead.owner_id = owner_id
        lead.updated_at = datetime.now()
        return lead
    
    def update_score(self, lead_id: int, score: int, score_category: LeadScore) -> Optional[Lead]:
        """Lead puanını güncelle"""
        lead = self._leads.get(lead_id)
        if not lead:
            return None
        lead.score = score
        lead.score_category = score_category
        lead.updated_at = datetime.now()
        return lead
    
    def convert_to_customer(self, lead_id: int, customer_id: int) -> Optional[Lead]:
        """Lead'i müşteriye dönüştür"""
        lead = self._leads.get(lead_id)
        if not lead:
            return None
        lead.status = LeadStatus.CONVERTED
        lead.converted_customer_id = customer_id
        lead.converted_date = datetime.now()
        lead.updated_at = datetime.now()
        return lead
    
    def count(self) -> int:
        """Toplam lead sayısı"""
        return len(self._leads)
    
    def count_by_status(self, status: LeadStatus) -> int:
        """Duruma göre lead sayısı"""
        return len([lead for lead in self._leads.values() if lead.status == status])


# Singleton instance
lead_repository = LeadRepository()
