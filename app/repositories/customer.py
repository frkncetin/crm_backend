"""In-Memory Customer Repository"""
from datetime import date, datetime
from typing import List, Optional
from app.models.customer import IndividualCustomer, ImportanceLevel, Sector


class CustomerRepository:
    """Müşteri veri erişim katmanı (In-Memory)"""
    
    def __init__(self):
        self._customers: dict[int, IndividualCustomer] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Fake müşteri verileri oluştur"""
        fake_customers = [
            IndividualCustomer(
                id=None,
                first_name="Ahmet",
                last_name="Yılmaz",
                email="ahmet.yilmaz@example.com",
                phone="+905551234567",
                address="Atatürk Cad. No:10 Daire:5",
                city="İstanbul",
                country="Türkiye",
                password="hashed_password_123",
                nat_id="12345678901",
                father_name="Mehmet",
                birth_date=date(1990, 5, 15),
                sector=Sector.TECHNOLOGY,
                importance_level=ImportanceLevel.HIGH,
                is_active=True,
                account_manager_id=1
            ),
            IndividualCustomer(
                id=None,
                first_name="Ayşe",
                last_name="Demir",
                email="ayse.demir@example.com",
                phone="+905552345678",
                address="İnönü Cad. No:25 Kat:3",
                city="Ankara",
                country="Türkiye",
                password="hashed_password_456",
                nat_id="98765432109",
                father_name="Ali",
                birth_date=date(1985, 8, 20),
                sector=Sector.FINANCE,
                importance_level=ImportanceLevel.MEDIUM,
                is_active=True,
                account_manager_id=2
            ),
            IndividualCustomer(
                id=None,
                first_name="Mehmet",
                last_name="Kaya",
                email="mehmet.kaya@example.com",
                phone="+905553456789",
                password="hashed_password_789",
                nat_id="11223344556",
                father_name="Hasan",
                birth_date=date(1992, 3, 10),
                sector=Sector.RETAIL,
                importance_level=ImportanceLevel.LOW,
                is_active=True,
                account_manager_id=1
            ),
            IndividualCustomer(
                id=None,
                first_name="Fatma",
                last_name="Şahin",
                email="fatma.sahin@example.com",
                phone="+905554567890",
                city="İzmir",
                password="hashed_password_321",
                nat_id="66778899001",
                father_name="İbrahim",
                birth_date=date(1988, 12, 5),
                sector=Sector.HEALTHCARE,
                importance_level=ImportanceLevel.VIP,
                is_active=True,
                account_manager_id=3
            ),
            IndividualCustomer(
                id=None,
                first_name="Can",
                last_name="Öztürk",
                email="can.ozturk@example.com",
                phone="+905555678901",
                password="hashed_password_654",
                nat_id="55443322110",
                father_name="Kemal",
                birth_date=date(1995, 7, 25),
                importance_level=ImportanceLevel.MEDIUM,
                is_active=True,
                account_manager_id=2
            )
        ]
        
        for customer in fake_customers:
            self.create(customer)
    
    def create(self, customer: IndividualCustomer) -> IndividualCustomer:
        """Yeni müşteri oluştur"""
        customer.id = self._next_id
        customer.created_at = datetime.now()
        self._customers[self._next_id] = customer
        self._next_id += 1
        return customer
    
    def get_all(self) -> List[IndividualCustomer]:
        """Tüm müşterileri getir"""
        return list(self._customers.values())
    
    def get_by_id(self, customer_id: int) -> Optional[IndividualCustomer]:
        """ID'ye göre müşteri getir"""
        return self._customers.get(customer_id)
    
    def get_by_email(self, email: str) -> Optional[IndividualCustomer]:
        """Email'e göre müşteri getir"""
        for customer in self._customers.values():
            if customer.email == email:
                return customer
        return None
    
    def get_by_nat_id(self, nat_id: str) -> Optional[IndividualCustomer]:
        """TC Kimlik No'ya göre müşteri getir"""
        for customer in self._customers.values():
            if customer.nat_id == nat_id:
                return customer
        return None
    
    def update(self, customer_id: int, customer: IndividualCustomer) -> Optional[IndividualCustomer]:
        """Müşteri güncelle"""
        if customer_id in self._customers:
            customer.id = customer_id
            customer.updated_at = datetime.now()
            self._customers[customer_id] = customer
            return customer
        return None
    
    def delete(self, customer_id: int) -> bool:
        """Müşteri sil"""
        if customer_id in self._customers:
            del self._customers[customer_id]
            return True
        return False
    
    def set_active_status(self, customer_id: int, is_active: bool) -> Optional[IndividualCustomer]:
        """Müşteri aktif/pasif durumunu değiştir"""
        customer = self._customers.get(customer_id)
        if customer:
            customer.is_active = is_active
            customer.updated_at = datetime.now()
            return customer
        return None
    
    def count(self) -> int:
        """Toplam müşteri sayısı"""
        return len(self._customers)
    
    def get_by_sector(self, sector: Sector) -> List[IndividualCustomer]:
        """Sektöre göre müşterileri getir"""
        return [c for c in self._customers.values() if c.sector == sector]
    
    def get_by_importance(self, importance_level: ImportanceLevel) -> List[IndividualCustomer]:
        """Önem seviyesine göre müşterileri getir"""
        return [c for c in self._customers.values() if c.importance_level == importance_level]
    
    def get_active_customers(self) -> List[IndividualCustomer]:
        """Aktif müşterileri getir"""
        return [c for c in self._customers.values() if c.is_active]


# Singleton instance
customer_repository = CustomerRepository()
