"""Lead Service - Business Logic Layer"""
from typing import List, Optional
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from app.models.lead import Lead, LeadSource, LeadStatus, LeadScore
from app.models.customer import IndividualCustomer, CorporateCustomer, CustomerType, Sector, ImportanceLevel
from app.schemas.lead import LeadCreate, LeadUpdate, LeadResponse, LeadConvertRequest, OwnerInfo
from app.repositories.lead import lead_repository
from app.repositories.customer import customer_repository
from app.repositories.corporate_customer import corporate_customer_repository
from app.repositories.account_manager import account_manager_repository


class LeadService:
    """Lead İş Mantığı Katmanı"""
    
    def __init__(self):
        self.repository = lead_repository
    
    def create_lead(self, lead_data: LeadCreate) -> LeadResponse:
        """Yeni lead oluştur"""
        
        # Email kontrolü
        existing_lead = self.repository.get_by_email(lead_data.email)
        if existing_lead:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu email adresi ile zaten bir lead kaydı var"
            )
        
        # Owner kontrolü (varsa)
        if lead_data.owner_id:
            owner = account_manager_repository.get_by_id(lead_data.owner_id)
            if not owner:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Sahip bulunamadı (ID: {lead_data.owner_id})"
                )
        
        # Lead oluştur
        lead = Lead(
            id=None,
            first_name=lead_data.first_name,
            last_name=lead_data.last_name,
            email=lead_data.email,
            phone=lead_data.phone,
            company_name=lead_data.company_name,
            job_title=lead_data.job_title,
            source=lead_data.source,
            status=LeadStatus.NEW,
            description=lead_data.description,
            first_contact_date=lead_data.first_contact_date,
            owner_id=lead_data.owner_id
        )
        
        # İlk puanlama yap
        score, score_category = self.calculate_lead_score(lead)
        lead.score = score
        lead.score_category = score_category
        
        created_lead = self.repository.create(lead)
        
        return self._to_response(created_lead)
    
    def get_all_leads(self) -> List[LeadResponse]:
        """Tüm leadleri listele"""
        leads = self.repository.get_all()
        return [self._to_response(lead) for lead in leads]
    
    def get_lead_by_id(self, lead_id: int) -> Optional[LeadResponse]:
        """ID'ye göre lead getir"""
        lead = self.repository.get_by_id(lead_id)
        if not lead:
            return None
        return self._to_response(lead)
    
    def get_leads_by_status(self, status: LeadStatus) -> List[LeadResponse]:
        """Duruma göre leadleri getir"""
        leads = self.repository.get_by_status(status)
        return [self._to_response(lead) for lead in leads]
    
    def get_leads_by_source(self, source: LeadSource) -> List[LeadResponse]:
        """Kaynağa göre leadleri getir"""
        leads = self.repository.get_by_source(source)
        return [self._to_response(lead) for lead in leads]
    
    def get_leads_by_score(self, score_category: LeadScore) -> List[LeadResponse]:
        """Puan kategorisine göre leadleri getir"""
        leads = self.repository.get_by_score_category(score_category)
        return [self._to_response(lead) for lead in leads]
    
    def get_leads_by_owner(self, owner_id: int) -> List[LeadResponse]:
        """Sahibe göre leadleri getir"""
        leads = self.repository.get_by_owner(owner_id)
        return [self._to_response(lead) for lead in leads]
    
    def get_unassigned_leads(self) -> List[LeadResponse]:
        """Atanmamış leadleri getir"""
        leads = self.repository.get_unassigned_leads()
        return [self._to_response(lead) for lead in leads]
    
    def update_lead(self, lead_id: int, lead_data: LeadUpdate) -> Optional[LeadResponse]:
        """Lead güncelle"""
        existing_lead = self.repository.get_by_id(lead_id)
        if not existing_lead:
            return None
        
        # Email güncelleniyorsa kontrol et
        if lead_data.email and lead_data.email != existing_lead.email:
            email_check = self.repository.get_by_email(lead_data.email)
            if email_check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bu email adresi zaten kayıtlı"
                )
        
        # Owner güncelleniyorsa kontrol et
        if lead_data.owner_id:
            owner = account_manager_repository.get_by_id(lead_data.owner_id)
            if not owner:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Sahip bulunamadı (ID: {lead_data.owner_id})"
                )
        
        # Güncellenmiş lead oluştur
        updated_lead = Lead(
            id=lead_id,
            first_name=lead_data.first_name if lead_data.first_name else existing_lead.first_name,
            last_name=lead_data.last_name if lead_data.last_name else existing_lead.last_name,
            email=lead_data.email if lead_data.email else existing_lead.email,
            phone=lead_data.phone if lead_data.phone else existing_lead.phone,
            company_name=lead_data.company_name if lead_data.company_name else existing_lead.company_name,
            job_title=lead_data.job_title if lead_data.job_title else existing_lead.job_title,
            source=lead_data.source if lead_data.source else existing_lead.source,
            status=lead_data.status if lead_data.status else existing_lead.status,
            description=lead_data.description if lead_data.description else existing_lead.description,
            first_contact_date=lead_data.first_contact_date if lead_data.first_contact_date else existing_lead.first_contact_date,
            score=lead_data.score if lead_data.score is not None else existing_lead.score,
            score_category=existing_lead.score_category,
            owner_id=lead_data.owner_id if lead_data.owner_id else existing_lead.owner_id,
            converted_customer_id=existing_lead.converted_customer_id,
            converted_date=existing_lead.converted_date,
            created_at=existing_lead.created_at
        )
        
        # Puan güncellenirse kategoriyi de güncelle
        if lead_data.score is not None:
            updated_lead.score_category = self._get_score_category(lead_data.score)
        
        self.repository.update(lead_id, updated_lead)
        return self._to_response(updated_lead)
    
    def delete_lead(self, lead_id: int) -> bool:
        """Lead sil"""
        return self.repository.delete(lead_id)
    
    def qualify_lead(self, lead_id: int) -> Optional[LeadResponse]:
        """Lead'i kalifiye et"""
        lead = self.repository.set_status(lead_id, LeadStatus.QUALIFIED)
        if not lead:
            return None
        
        # Puanı artır
        new_score = min(lead.score + 20, 100)
        self.repository.update_score(lead_id, new_score, self._get_score_category(new_score))
        
        updated_lead = self.repository.get_by_id(lead_id)
        return self._to_response(updated_lead)
    
    def disqualify_lead(self, lead_id: int) -> Optional[LeadResponse]:
        """Lead'i diskalifiye et"""
        lead = self.repository.set_status(lead_id, LeadStatus.UNQUALIFIED)
        if not lead:
            return None
        return self._to_response(lead)
    
    def assign_owner(self, lead_id: int, owner_id: int) -> Optional[LeadResponse]:
        """Lead'e sahip ata"""
        # Owner kontrolü
        owner = account_manager_repository.get_by_id(owner_id)
        if not owner:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Sahip bulunamadı (ID: {owner_id})"
            )
        
        lead = self.repository.assign_owner(lead_id, owner_id)
        if not lead:
            return None
        
        # Sahip atandığında puanı artır
        new_score = min(lead.score + 10, 100)
        self.repository.update_score(lead_id, new_score, self._get_score_category(new_score))
        
        updated_lead = self.repository.get_by_id(lead_id)
        return self._to_response(updated_lead)
    
    def convert_lead_to_customer(self, lead_id: int, convert_data: LeadConvertRequest) -> dict:
        """Lead'i müşteriye dönüştür"""
        lead = self.repository.get_by_id(lead_id)
        if not lead:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Lead bulunamadı (ID: {lead_id})"
            )
        
        if lead.status == LeadStatus.CONVERTED:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bu lead zaten müşteriye dönüştürülmüş"
            )
        
        if lead.status != LeadStatus.QUALIFIED:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Sadece kalifiye edilmiş leadler müşteriye dönüştürülebilir"
            )
        
        # Account Manager belirleme
        account_manager_id = convert_data.account_manager_id if convert_data.account_manager_id else lead.owner_id
        if account_manager_id:
            am = account_manager_repository.get_by_id(account_manager_id)
            if not am:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Account Manager bulunamadı (ID: {account_manager_id})"
                )
        
        # Müşteri tipi kontrolü
        if convert_data.customer_type == "individual":
            # Bireysel müşteri oluştur
            if not convert_data.nat_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bireysel müşteri için TC Kimlik No gerekli"
                )
            
            customer = IndividualCustomer(
                id=None,
                customer_type=CustomerType.INDIVIDUAL,
                first_name=lead.first_name,
                last_name=lead.last_name,
                email=lead.email,
                phone=lead.phone,
                password="hashed_default_password",  # Geçici şifre
                nat_id=convert_data.nat_id,
                father_name=convert_data.father_name,
                birth_date=convert_data.birth_date,
                account_manager_id=account_manager_id
            )
            
            created_customer = customer_repository.create(customer)
            customer_id = created_customer.id
            
        elif convert_data.customer_type == "corporate":
            # Kurumsal müşteri oluştur
            if not convert_data.tax_number:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Kurumsal müşteri için Vergi No gerekli"
                )
            
            if not lead.company_name:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Lead'de şirket adı bulunmuyor"
                )
            
            customer = CorporateCustomer(
                id=None,
                customer_type=CustomerType.CORPORATE,
                company_name=lead.company_name,
                tax_number=convert_data.tax_number,
                email=lead.email,
                phone=lead.phone,
                contact_person=convert_data.contact_person if convert_data.contact_person else f"{lead.first_name} {lead.last_name}",
                employee_count=convert_data.employee_count,
                annual_revenue=convert_data.annual_revenue,
                account_manager_id=account_manager_id
            )
            
            created_customer = corporate_customer_repository.create(customer)
            customer_id = created_customer.id
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Geçersiz müşteri tipi"
            )
        
        # Lead'i dönüştürülmüş olarak işaretle
        self.repository.convert_to_customer(lead_id, customer_id)
        
        return {
            "lead_id": lead_id,
            "customer_id": customer_id,
            "customer_type": convert_data.customer_type,
            "converted_date": datetime.now().isoformat()
        }
    
    def calculate_lead_score(self, lead: Lead) -> tuple[int, LeadScore]:
        """Lead puanını hesapla (0-100)"""
        score = 0
        
        # Kaynak bazlı puan (0-25)
        source_scores = {
            LeadSource.REFERRAL: 25,
            LeadSource.CAMPAIGN: 20,
            LeadSource.WEB: 15,
            LeadSource.EVENT: 15,
            LeadSource.SOCIAL_MEDIA: 10,
            LeadSource.PARTNER: 20,
            LeadSource.COLD_CALL: 5,
            LeadSource.OTHER: 10
        }
        score += source_scores.get(lead.source, 10)
        
        # İlk temas tarihine göre puan (0-20) - Yakın tarihler daha yüksek puan
        days_since_contact = (datetime.now() - lead.first_contact_date).days
        if days_since_contact <= 3:
            score += 20
        elif days_since_contact <= 7:
            score += 15
        elif days_since_contact <= 14:
            score += 10
        elif days_since_contact <= 30:
            score += 5
        
        # Şirket bilgisi varsa puan (0-15)
        if lead.company_name:
            score += 15
        
        # İletişim bilgileri tamlığı (0-15)
        if lead.phone:
            score += 10
        if lead.job_title:
            score += 5
        
        # Sahip atanmışsa puan (0-10)
        if lead.owner_id:
            score += 10
        
        # Açıklama detaylıysa puan (0-15)
        if lead.description and len(lead.description) > 50:
            score += 15
        elif lead.description:
            score += 5
        
        # Toplam 100 üzerinden
        score = min(score, 100)
        
        # Kategori belirle
        score_category = self._get_score_category(score)
        
        return score, score_category
    
    def _get_score_category(self, score: int) -> LeadScore:
        """Puana göre kategori belirle"""
        if score >= 76:
            return LeadScore.VERY_HOT
        elif score >= 51:
            return LeadScore.HOT
        elif score >= 26:
            return LeadScore.WARM
        else:
            return LeadScore.COLD
    
    def _to_response(self, lead: Lead) -> LeadResponse:
        """Model'i Response Schema'ya dönüştür"""
        # Owner bilgisini getir
        owner_info = None
        if lead.owner_id:
            owner = account_manager_repository.get_by_id(lead.owner_id)
            if owner:
                owner_info = OwnerInfo(
                    id=owner.id,
                    first_name=owner.first_name,
                    last_name=owner.last_name,
                    full_name=f"{owner.first_name} {owner.last_name}"
                )
        
        return LeadResponse(
            id=lead.id,
            first_name=lead.first_name,
            last_name=lead.last_name,
            full_name=f"{lead.first_name} {lead.last_name}",
            email=lead.email,
            phone=lead.phone,
            company_name=lead.company_name,
            job_title=lead.job_title,
            source=lead.source,
            status=lead.status,
            description=lead.description,
            first_contact_date=lead.first_contact_date,
            score=lead.score,
            score_category=lead.score_category,
            owner_id=lead.owner_id,
            owner=owner_info,
            converted_customer_id=lead.converted_customer_id,
            converted_date=lead.converted_date,
            created_at=lead.created_at,
            updated_at=lead.updated_at
        )


# Singleton instance
lead_service = LeadService()
