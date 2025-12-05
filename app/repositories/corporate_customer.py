"""In-Memory Corporate Customer Repository"""
from datetime import date, datetime
from typing import List, Optional
from app.models.customer import CorporateCustomer, Sector, ImportanceLevel


class CorporateCustomerRepository:
    """Kurumsal Müşteri veri erişim katmanı (In-Memory)"""
    
    def __init__(self):
        self._customers: dict[int, CorporateCustomer] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Fake kurumsal müşteri verileri oluştur"""
        fake_customers = [
            CorporateCustomer(
                id=None,
                company_name="ABC Teknoloji A.Ş.",
                tax_number="1234567890",
                email="info@abcteknoloji.com",
                phone="+902121234567",
                address="Maslak Mah. Büyükdere Cad. No:100",
                city="İstanbul",
                country="Türkiye",
                website="https://www.abcteknoloji.com",
                sector=Sector.TECHNOLOGY,
                employee_count=150,
                annual_revenue=5000000.0,
                importance_level=ImportanceLevel.VIP,
                is_active=True,
                account_manager_id=1,
                contact_person_name="Mehmet Yılmaz",
                contact_person_title="Genel Müdür",
                contact_person_phone="+905551234567",
                contact_person_email="mehmet.yilmaz@abcteknoloji.com"
            ),
            CorporateCustomer(
                id=None,
                company_name="XYZ Finans Ltd.",
                tax_number="9876543210",
                email="contact@xyzfinans.com",
                phone="+902129876543",
                address="Levent Mah. Nispetiye Cad. No:50",
                city="İstanbul",
                country="Türkiye",
                sector=Sector.FINANCE,
                employee_count=75,
                importance_level=ImportanceLevel.HIGH,
                is_active=True,
                account_manager_id=2,
                contact_person_name="Ayşe Demir",
                contact_person_title="Finans Müdürü",
                contact_person_phone="+905552345678"
            )
        ]
        
        for customer in fake_customers:
            self.create(customer)
    
    def create(self, customer: CorporateCustomer) -> CorporateCustomer:
        """Yeni kurumsal müşteri oluştur"""
        customer.id = self._next_id
        customer.created_at = datetime.now()
        self._customers[self._next_id] = customer
        self._next_id += 1
        return customer
    
    def get_all(self) -> List[CorporateCustomer]:
        """Tüm kurumsal müşterileri getir"""
        return list(self._customers.values())
    
    def get_by_id(self, customer_id: int) -> Optional[CorporateCustomer]:
        """ID'ye göre kurumsal müşteri getir"""
        return self._customers.get(customer_id)
    
    def get_by_email(self, email: str) -> Optional[CorporateCustomer]:
        """Email'e göre kurumsal müşteri getir"""
        for customer in self._customers.values():
            if customer.email == email:
                return customer
        return None
    
    def get_by_tax_number(self, tax_number: str) -> Optional[CorporateCustomer]:
        """Vergi numarasına göre kurumsal müşteri getir"""
        for customer in self._customers.values():
            if customer.tax_number == tax_number:
                return customer
        return None
    
    def update(self, customer_id: int, customer: CorporateCustomer) -> Optional[CorporateCustomer]:
        """Kurumsal müşteri güncelle"""
        if customer_id in self._customers:
            customer.id = customer_id
            customer.updated_at = datetime.now()
            self._customers[customer_id] = customer
            return customer
        return None
    
    def delete(self, customer_id: int) -> bool:
        """Kurumsal müşteri sil"""
        if customer_id in self._customers:
            del self._customers[customer_id]
            return True
        return False
    
    def set_active_status(self, customer_id: int, is_active: bool) -> Optional[CorporateCustomer]:
        """Müşteri aktif/pasif durumunu değiştir"""
        customer = self._customers.get(customer_id)
        if customer:
            customer.is_active = is_active
            customer.updated_at = datetime.now()
            return customer
        return None
    
    def count(self) -> int:
        """Toplam kurumsal müşteri sayısı"""
        return len(self._customers)
    
    def get_by_sector(self, sector: Sector) -> List[CorporateCustomer]:
        """Sektöre göre müşterileri getir"""
        return [c for c in self._customers.values() if c.sector == sector]
    
    def get_by_importance(self, importance_level: ImportanceLevel) -> List[CorporateCustomer]:
        """Önem seviyesine göre müşterileri getir"""
        return [c for c in self._customers.values() if c.importance_level == importance_level]
    
    def get_active_customers(self) -> List[CorporateCustomer]:
        """Aktif müşterileri getir"""
        return [c for c in self._customers.values() if c.is_active]


# Singleton instance
corporate_customer_repository = CorporateCustomerRepository()
