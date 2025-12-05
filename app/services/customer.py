"""Customer Business Service Layer"""
from typing import List, Optional
from fastapi import HTTPException, status
from app.models.customer import IndividualCustomer, CorporateCustomer
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerUpdate, AccountManagerInfo
from app.schemas.corporate_customer import CorporateCustomerCreate, CorporateCustomerUpdate, CorporateCustomerResponse
from app.repositories.customer import customer_repository
from app.repositories.corporate_customer import corporate_customer_repository
from app.repositories.account_manager import account_manager_repository


class CustomerService:
    """Müşteri iş mantığı katmanı"""
    
    def __init__(self):
        self.repository = customer_repository
    
    def create_customer(self, customer_data: CustomerCreate) -> CustomerResponse:
        """Yeni bireysel müşteri oluştur"""
        
        # Email kontrolü
        existing_customer = self.repository.get_by_email(customer_data.email)
        if existing_customer:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu email adresi zaten kayıtlı"
            )
        
        # TC Kimlik No kontrolü
        existing_nat_id = self.repository.get_by_nat_id(customer_data.nat_id)
        if existing_nat_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu TC Kimlik No zaten kayıtlı"
            )
        
        # Account Manager kontrolü
        account_manager = account_manager_repository.get_by_id(customer_data.account_manager_id)
        if not account_manager:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Müşteri sorumlusu bulunamadı (ID: {customer_data.account_manager_id})"
            )
        
        # Müşteri oluştur
        customer = IndividualCustomer(
            id=None,
            first_name=customer_data.first_name,
            last_name=customer_data.last_name,
            email=customer_data.email,
            password=self._hash_password(customer_data.password),
            nat_id=customer_data.nat_id,
            father_name=customer_data.father_name,
            birth_date=customer_data.birth_date,
            account_manager_id=customer_data.account_manager_id
        )
        
        created_customer = self.repository.create(customer)
        
        return self._to_response(created_customer)
    
    def get_all_customers(self) -> List[CustomerResponse]:
        """Tüm müşterileri listele"""
        customers = self.repository.get_all()
        return [self._to_response(customer) for customer in customers]
    
    def get_customer_by_id(self, customer_id: int) -> CustomerResponse:
        """ID'ye göre müşteri getir"""
        customer = self.repository.get_by_id(customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        return self._to_response(customer)
    
    def get_customer_count(self) -> int:
        """Toplam müşteri sayısı"""
        return self.repository.count()
    
    def update_customer(self, customer_id: int, customer_data: CustomerUpdate) -> CustomerResponse:
        """Müşteri güncelle"""
        # Mevcut müşteriyi kontrol et
        existing_customer = self.repository.get_by_id(customer_id)
        if not existing_customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        
        # Email güncelleniyorsa ve başka bir müşteri tarafından kullanılıyorsa hata ver
        if customer_data.email and customer_data.email != existing_customer.email:
            email_check = self.repository.get_by_email(customer_data.email)
            if email_check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bu email adresi zaten kayıtlı"
                )
        
        # TC Kimlik No güncelleniyorsa ve başka bir müşteri tarafından kullanılıyorsa hata ver
        if customer_data.nat_id and customer_data.nat_id != existing_customer.nat_id:
            nat_id_check = self.repository.get_by_nat_id(customer_data.nat_id)
            if nat_id_check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bu TC Kimlik No zaten kayıtlı"
                )
        
        # Account Manager güncelleniyorsa kontrol et
        if customer_data.account_manager_id:
            account_manager = account_manager_repository.get_by_id(customer_data.account_manager_id)
            if not account_manager:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Müşteri sorumlusu bulunamadı (ID: {customer_data.account_manager_id})"
                )
        
        # Sadece gönderilen alanları güncelle
        updated_customer = IndividualCustomer(
            id=customer_id,
            customer_type=existing_customer.customer_type,
            first_name=customer_data.first_name if customer_data.first_name else existing_customer.first_name,
            last_name=customer_data.last_name if customer_data.last_name else existing_customer.last_name,
            email=customer_data.email if customer_data.email else existing_customer.email,
            phone=customer_data.phone if customer_data.phone else existing_customer.phone,
            address=customer_data.address if customer_data.address else existing_customer.address,
            city=customer_data.city if customer_data.city else existing_customer.city,
            country=customer_data.country if customer_data.country else existing_customer.country,
            password=self._hash_password(customer_data.password) if customer_data.password else existing_customer.password,
            nat_id=customer_data.nat_id if customer_data.nat_id else existing_customer.nat_id,
            father_name=customer_data.father_name if customer_data.father_name else existing_customer.father_name,
            birth_date=customer_data.birth_date if customer_data.birth_date else existing_customer.birth_date,
            sector=customer_data.sector if customer_data.sector else existing_customer.sector,
            importance_level=customer_data.importance_level if customer_data.importance_level else existing_customer.importance_level,
            is_active=customer_data.is_active if customer_data.is_active is not None else existing_customer.is_active,
            account_manager_id=customer_data.account_manager_id if customer_data.account_manager_id else existing_customer.account_manager_id,
            created_at=existing_customer.created_at
        )
        
        self.repository.update(customer_id, updated_customer)
        return self._to_response(updated_customer)
    
    def delete_customer(self, customer_id: int) -> bool:
        """Müşteri sil"""
        customer = self.repository.get_by_id(customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        return self.repository.delete(customer_id)
    
    def deactivate_customer(self, customer_id: int) -> CustomerResponse:
        """Müşteriyi pasife al"""
        customer = self.repository.set_active_status(customer_id, False)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        return self._to_response(customer)
    
    def activate_customer(self, customer_id: int) -> CustomerResponse:
        """Müşteriyi aktif et"""
        customer = self.repository.set_active_status(customer_id, True)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        return self._to_response(customer)
    
    def _hash_password(self, password: str) -> str:
        """Şifreyi hashle (şimdilik basit bir simülasyon)"""
        # Gerçek uygulamada passlib veya bcrypt kullanılmalı
        return f"hashed_{password}"
    
    def _to_response(self, customer: IndividualCustomer) -> CustomerResponse:
        """Model'i Response Schema'ya dönüştür"""
        # Account Manager bilgisini getir
        account_manager_info = None
        if customer.account_manager_id:
            account_manager = account_manager_repository.get_by_id(customer.account_manager_id)
            if account_manager:
                account_manager_info = AccountManagerInfo(
                    id=account_manager.id,
                    first_name=account_manager.first_name,
                    last_name=account_manager.last_name,
                    full_name=f"{account_manager.first_name} {account_manager.last_name}"
                )
        
        return CustomerResponse(
            id=customer.id,
            customer_type=customer.customer_type,
            first_name=customer.first_name,
            last_name=customer.last_name,
            email=customer.email,
            phone=customer.phone,
            address=customer.address,
            city=customer.city,
            country=customer.country,
            nat_id=customer.nat_id,
            father_name=customer.father_name,
            birth_date=customer.birth_date,
            sector=customer.sector,
            importance_level=customer.importance_level,
            is_active=customer.is_active,
            created_at=customer.created_at,
            updated_at=customer.updated_at,
            account_manager=account_manager_info
        )


class CorporateCustomerService:
    """Kurumsal Müşteri iş mantığı katmanı"""
    
    def __init__(self):
        self.repository = corporate_customer_repository
    
    def create_corporate_customer(self, customer_data: CorporateCustomerCreate) -> CorporateCustomerResponse:
        """Yeni kurumsal müşteri oluştur"""
        
        # Email kontrolü
        existing_customer = self.repository.get_by_email(customer_data.email)
        if existing_customer:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu email adresi zaten kayıtlı"
            )
        
        # Vergi No kontrolü
        existing_tax = self.repository.get_by_tax_number(customer_data.tax_number)
        if existing_tax:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu Vergi No zaten kayıtlı"
            )
        
        # Account Manager kontrolü
        if customer_data.account_manager_id:
            account_manager = account_manager_repository.get_by_id(customer_data.account_manager_id)
            if not account_manager:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Müşteri sorumlusu bulunamadı (ID: {customer_data.account_manager_id})"
                )
        
        # Kurumsal müşteri oluştur
        customer = CorporateCustomer(
            id=None,
            company_name=customer_data.company_name,
            tax_number=customer_data.tax_number,
            email=customer_data.email,
            phone=customer_data.phone,
            address=customer_data.address,
            city=customer_data.city,
            country=customer_data.country,
            sector=customer_data.sector,
            importance_level=customer_data.importance_level,
            employee_count=customer_data.employee_count,
            annual_revenue=customer_data.annual_revenue,
            contact_person=customer_data.contact_person,
            account_manager_id=customer_data.account_manager_id
        )
        
        created_customer = self.repository.create(customer)
        
        return self._to_response(created_customer)
    
    def get_all_corporate_customers(self) -> List[CorporateCustomerResponse]:
        """Tüm kurumsal müşterileri listele"""
        customers = self.repository.get_all()
        return [self._to_response(customer) for customer in customers]
    
    def get_active_corporate_customers(self) -> List[CorporateCustomerResponse]:
        """Sadece aktif kurumsal müşterileri listele"""
        customers = self.repository.get_active_customers()
        return [self._to_response(customer) for customer in customers]
    
    def get_corporate_customer_by_id(self, customer_id: int) -> Optional[CorporateCustomerResponse]:
        """ID'ye göre kurumsal müşteri getir"""
        customer = self.repository.get_by_id(customer_id)
        if not customer:
            return None
        return self._to_response(customer)
    
    def get_corporate_customer_by_tax_number(self, tax_number: str) -> Optional[CorporateCustomerResponse]:
        """Vergi No'ya göre kurumsal müşteri getir"""
        customer = self.repository.get_by_tax_number(tax_number)
        if not customer:
            return None
        return self._to_response(customer)
    
    def update_corporate_customer(self, customer_id: int, customer_data: CorporateCustomerUpdate) -> Optional[CorporateCustomerResponse]:
        """Kurumsal müşteri güncelle"""
        # Mevcut müşteriyi kontrol et
        existing_customer = self.repository.get_by_id(customer_id)
        if not existing_customer:
            return None
        
        # Email güncelleniyorsa ve başka bir müşteri tarafından kullanılıyorsa hata ver
        if customer_data.email and customer_data.email != existing_customer.email:
            email_check = self.repository.get_by_email(customer_data.email)
            if email_check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bu email adresi zaten kayıtlı"
                )
        
        # Vergi No güncelleniyorsa ve başka bir müşteri tarafından kullanılıyorsa hata ver
        if customer_data.tax_number and customer_data.tax_number != existing_customer.tax_number:
            tax_check = self.repository.get_by_tax_number(customer_data.tax_number)
            if tax_check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bu Vergi No zaten kayıtlı"
                )
        
        # Account Manager güncelleniyorsa kontrol et
        if customer_data.account_manager_id:
            account_manager = account_manager_repository.get_by_id(customer_data.account_manager_id)
            if not account_manager:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Müşteri sorumlusu bulunamadı (ID: {customer_data.account_manager_id})"
                )
        
        # Sadece gönderilen alanları güncelle
        updated_customer = CorporateCustomer(
            id=customer_id,
            customer_type=existing_customer.customer_type,
            company_name=customer_data.company_name if customer_data.company_name else existing_customer.company_name,
            tax_number=customer_data.tax_number if customer_data.tax_number else existing_customer.tax_number,
            email=customer_data.email if customer_data.email else existing_customer.email,
            phone=customer_data.phone if customer_data.phone else existing_customer.phone,
            address=customer_data.address if customer_data.address else existing_customer.address,
            city=customer_data.city if customer_data.city else existing_customer.city,
            country=customer_data.country if customer_data.country else existing_customer.country,
            sector=customer_data.sector if customer_data.sector else existing_customer.sector,
            importance_level=customer_data.importance_level if customer_data.importance_level else existing_customer.importance_level,
            employee_count=customer_data.employee_count if customer_data.employee_count else existing_customer.employee_count,
            annual_revenue=customer_data.annual_revenue if customer_data.annual_revenue else existing_customer.annual_revenue,
            contact_person=customer_data.contact_person if customer_data.contact_person else existing_customer.contact_person,
            is_active=customer_data.is_active if customer_data.is_active is not None else existing_customer.is_active,
            account_manager_id=customer_data.account_manager_id if customer_data.account_manager_id else existing_customer.account_manager_id,
            created_at=existing_customer.created_at
        )
        
        self.repository.update(customer_id, updated_customer)
        return self._to_response(updated_customer)
    
    def delete_corporate_customer(self, customer_id: int) -> bool:
        """Kurumsal müşteri sil"""
        return self.repository.delete(customer_id)
    
    def deactivate_corporate_customer(self, customer_id: int) -> Optional[CorporateCustomerResponse]:
        """Kurumsal müşteriyi pasife al"""
        customer = self.repository.set_active_status(customer_id, False)
        if not customer:
            return None
        return self._to_response(customer)
    
    def activate_corporate_customer(self, customer_id: int) -> Optional[CorporateCustomerResponse]:
        """Kurumsal müşteriyi aktif et"""
        customer = self.repository.set_active_status(customer_id, True)
        if not customer:
            return None
        return self._to_response(customer)
    
    def _to_response(self, customer: CorporateCustomer) -> CorporateCustomerResponse:
        """Model'i Response Schema'ya dönüştür"""
        # Account Manager bilgisini getir
        account_manager_info = None
        if customer.account_manager_id:
            account_manager = account_manager_repository.get_by_id(customer.account_manager_id)
            if account_manager:
                account_manager_info = AccountManagerInfo(
                    id=account_manager.id,
                    first_name=account_manager.first_name,
                    last_name=account_manager.last_name,
                    full_name=f"{account_manager.first_name} {account_manager.last_name}"
                )
        
        return CorporateCustomerResponse(
            id=customer.id,
            customer_type=customer.customer_type,
            company_name=customer.company_name,
            tax_number=customer.tax_number,
            email=customer.email,
            phone=customer.phone,
            address=customer.address,
            city=customer.city,
            country=customer.country,
            sector=customer.sector,
            importance_level=customer.importance_level,
            employee_count=customer.employee_count,
            annual_revenue=customer.annual_revenue,
            contact_person=customer.contact_person,
            is_active=customer.is_active,
            created_at=customer.created_at,
            updated_at=customer.updated_at,
            account_manager=account_manager_info
        )


# Singleton instances
customer_service = CustomerService()
corporate_customer_service = CorporateCustomerService()
