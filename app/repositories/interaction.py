"""In-Memory Customer Interaction Repository"""
from datetime import datetime
from typing import List, Optional
from app.models.interaction import CustomerInteraction, InteractionType


class InteractionRepository:
    """Müşteri Etkileşim veri erişim katmanı (In-Memory)"""
    
    def __init__(self):
        self._interactions: dict[int, CustomerInteraction] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Fake etkileşim verileri oluştur"""
        fake_interactions = [
            CustomerInteraction(
                id=None,
                customer_id=1,
                interaction_type=InteractionType.MEETING,
                subject="İlk Görüşme",
                description="Müşteri ile tanışma toplantısı yapıldı",
                interaction_date=datetime(2025, 11, 15, 14, 0),
                duration_minutes=45,
                location="Müşteri Ofisi",
                attendees="Ahmet Yılmaz, Ayşe Kara",
                outcome="Müşteri ihtiyaçları belirlendi, demo planlandı",
                follow_up_required=True,
                follow_up_date=datetime(2025, 11, 22, 10, 0)
            ),
            CustomerInteraction(
                id=None,
                customer_id=1,
                interaction_type=InteractionType.CALL,
                subject="Telefon Görüşmesi - Fiyat Bilgisi",
                description="Ürün fiyatlandırması hakkında bilgi verildi",
                interaction_date=datetime(2025, 11, 20, 11, 30),
                duration_minutes=15,
                outcome="Müşteri fiyatları uygun buldu"
            ),
            CustomerInteraction(
                id=None,
                customer_id=2,
                interaction_type=InteractionType.EMAIL,
                subject="Teklif Gönderimi",
                description="Detaylı fiyat teklifi e-posta ile gönderildi",
                interaction_date=datetime(2025, 11, 18, 9, 0),
                follow_up_required=True,
                follow_up_date=datetime(2025, 11, 25, 10, 0)
            )
        ]
        
        for interaction in fake_interactions:
            self.create(interaction)
    
    def create(self, interaction: CustomerInteraction) -> CustomerInteraction:
        """Yeni etkileşim oluştur"""
        interaction.id = self._next_id
        interaction.created_at = datetime.now()
        self._interactions[self._next_id] = interaction
        self._next_id += 1
        return interaction
    
    def get_all(self) -> List[CustomerInteraction]:
        """Tüm etkileşimleri getir"""
        return list(self._interactions.values())
    
    def get_by_id(self, interaction_id: int) -> Optional[CustomerInteraction]:
        """ID'ye göre etkileşim getir"""
        return self._interactions.get(interaction_id)
    
    def get_by_customer_id(self, customer_id: int) -> List[CustomerInteraction]:
        """Müşteri ID'sine göre tüm etkileşimleri getir"""
        return [i for i in self._interactions.values() if i.customer_id == customer_id]
    
    def get_by_type(self, interaction_type: InteractionType) -> List[CustomerInteraction]:
        """Etkileşim tipine göre getir"""
        return [i for i in self._interactions.values() if i.interaction_type == interaction_type]
    
    def get_requiring_followup(self) -> List[CustomerInteraction]:
        """Takip gerektiren etkileşimleri getir"""
        return [i for i in self._interactions.values() if i.follow_up_required and i.follow_up_date]
    
    def update(self, interaction_id: int, interaction: CustomerInteraction) -> Optional[CustomerInteraction]:
        """Etkileşim güncelle"""
        if interaction_id in self._interactions:
            interaction.id = interaction_id
            interaction.updated_at = datetime.now()
            self._interactions[interaction_id] = interaction
            return interaction
        return None
    
    def delete(self, interaction_id: int) -> bool:
        """Etkileşim sil"""
        if interaction_id in self._interactions:
            del self._interactions[interaction_id]
            return True
        return False
    
    def count(self) -> int:
        """Toplam etkileşim sayısı"""
        return len(self._interactions)
    
    def count_by_customer(self, customer_id: int) -> int:
        """Müşteri bazında etkileşim sayısı"""
        return len(self.get_by_customer_id(customer_id))


# Singleton instance
interaction_repository = InteractionRepository()
