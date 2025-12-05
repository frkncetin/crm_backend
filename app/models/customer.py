"""Customer Domain Models"""
from datetime import date, datetime
from typing import Optional
from enum import Enum
from pydantic import BaseModel, EmailStr, Field


class CustomerType(str, Enum):
    """Müşteri Tipi"""
    INDIVIDUAL = "individual"  # Bireysel
    CORPORATE = "corporate"    # Kurumsal


class Sector(str, Enum):
    """Sektör Tanımları"""
    TECHNOLOGY = "technology"           # Teknoloji
    FINANCE = "finance"                 # Finans
    HEALTHCARE = "healthcare"           # Sağlık
    EDUCATION = "education"             # Eğitim
    RETAIL = "retail"                   # Perakende
    MANUFACTURING = "manufacturing"     # İmalat
    CONSTRUCTION = "construction"       # İnşaat
    TRANSPORTATION = "transportation"   # Ulaşım
    ENERGY = "energy"                   # Enerji
    TELECOM = "telecom"                 # Telekomünikasyon
    REAL_ESTATE = "real_estate"         # Gayrimenkul
    FOOD_BEVERAGE = "food_beverage"     # Gıda ve İçecek
    TOURISM = "tourism"                 # Turizm
    AGRICULTURE = "agriculture"         # Tarım
    AUTOMOTIVE = "automotive"           # Otomotiv
    MEDIA = "media"                     # Medya
    CONSULTING = "consulting"           # Danışmanlık
    LEGAL = "legal"                     # Hukuk
    OTHER = "other"                     # Diğer


class ImportanceLevel(str, Enum):
    """Müşteri Önem Seviyesi"""
    LOW = "low"           # Düşük
    MEDIUM = "medium"     # Orta
    HIGH = "high"         # Yüksek
    VIP = "vip"           # VIP


class IndividualCustomer(BaseModel):
    """Bireysel Müşteri Modeli"""
    
    id: Optional[int] = None
    customer_type: CustomerType = Field(default=CustomerType.INDIVIDUAL, description="Müşteri tipi")
    first_name: str = Field(..., min_length=2, max_length=50, description="Müşteri adı")
    last_name: str = Field(..., min_length=2, max_length=50, description="Müşteri soyadı")
    email: EmailStr = Field(..., description="E-posta adresi")
    phone: Optional[str] = Field(None, min_length=10, max_length=20, description="Telefon numarası")
    address: Optional[str] = Field(None, max_length=500, description="Adres")
    city: Optional[str] = Field(None, max_length=100, description="Şehir")
    country: Optional[str] = Field(None, max_length=100, description="Ülke")
    password: str = Field(..., min_length=6, description="Şifre")
    nat_id: str = Field(..., min_length=11, max_length=11, description="TC Kimlik No")
    father_name: str = Field(..., min_length=2, max_length=50, description="Baba adı")
    birth_date: date = Field(..., description="Doğum tarihi")
    sector: Optional[Sector] = Field(None, description="Sektör")
    importance_level: ImportanceLevel = Field(default=ImportanceLevel.MEDIUM, description="Önem seviyesi")
    is_active: bool = Field(default=True, description="Aktif/Pasif durum")
    account_manager_id: Optional[int] = Field(None, description="Müşteri Sorumlusu ID")
    created_at: datetime = Field(default_factory=datetime.now, description="Oluşturulma tarihi")
    updated_at: Optional[datetime] = Field(None, description="Güncellenme tarihi")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "customer_type": "individual",
                "first_name": "Ahmet",
                "last_name": "Yılmaz",
                "email": "ahmet.yilmaz@example.com",
                "phone": "+905551234567",
                "address": "Atatürk Cad. No:10 Daire:5",
                "city": "İstanbul",
                "country": "Türkiye",
                "password": "secure123",
                "nat_id": "12345678901",
                "father_name": "Mehmet",
                "birth_date": "1990-05-15",
                "sector": "technology",
                "importance_level": "medium",
                "is_active": True,
                "account_manager_id": 1
            }
        }


class CorporateCustomer(BaseModel):
    """Kurumsal Müşteri Modeli"""
    
    id: Optional[int] = None
    customer_type: CustomerType = Field(default=CustomerType.CORPORATE, description="Müşteri tipi")
    company_name: str = Field(..., min_length=2, max_length=200, description="Şirket adı")
    tax_number: str = Field(..., min_length=10, max_length=20, description="Vergi numarası")
    email: EmailStr = Field(..., description="E-posta adresi")
    phone: Optional[str] = Field(None, min_length=10, max_length=20, description="Telefon numarası")
    address: Optional[str] = Field(None, max_length=500, description="Adres")
    city: Optional[str] = Field(None, max_length=100, description="Şehir")
    country: Optional[str] = Field(None, max_length=100, description="Ülke")
    website: Optional[str] = Field(None, max_length=200, description="Website")
    sector: Sector = Field(..., description="Sektör")
    employee_count: Optional[int] = Field(None, ge=1, description="Çalışan sayısı")
    annual_revenue: Optional[float] = Field(None, ge=0, description="Yıllık ciro")
    importance_level: ImportanceLevel = Field(default=ImportanceLevel.MEDIUM, description="Önem seviyesi")
    is_active: bool = Field(default=True, description="Aktif/Pasif durum")
    account_manager_id: Optional[int] = Field(None, description="Müşteri Sorumlusu ID")
    contact_person_name: Optional[str] = Field(None, max_length=100, description="İletişim kişisi adı")
    contact_person_title: Optional[str] = Field(None, max_length=100, description="İletişim kişisi ünvanı")
    contact_person_phone: Optional[str] = Field(None, max_length=20, description="İletişim kişisi telefonu")
    contact_person_email: Optional[EmailStr] = Field(None, description="İletişim kişisi e-posta")
    created_at: datetime = Field(default_factory=datetime.now, description="Oluşturulma tarihi")
    updated_at: Optional[datetime] = Field(None, description="Güncellenme tarihi")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "customer_type": "corporate",
                "company_name": "ABC Teknoloji A.Ş.",
                "tax_number": "1234567890",
                "email": "info@abcteknoloji.com",
                "phone": "+902121234567",
                "address": "Maslak Mah. Büyükdere Cad. No:100",
                "city": "İstanbul",
                "country": "Türkiye",
                "website": "https://www.abcteknoloji.com",
                "sector": "technology",
                "employee_count": 150,
                "annual_revenue": 5000000.0,
                "importance_level": "high",
                "is_active": True,
                "account_manager_id": 1,
                "contact_person_name": "Mehmet Yılmaz",
                "contact_person_title": "Genel Müdür",
                "contact_person_phone": "+905551234567",
                "contact_person_email": "mehmet.yilmaz@abcteknoloji.com"
            }
        }
