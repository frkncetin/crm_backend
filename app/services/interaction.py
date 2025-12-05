"""Customer Interaction Business Service Layer"""
from typing import List
from fastapi import HTTPException, status
from app.models.interaction import CustomerInteraction, InteractionType
from app.schemas.interaction import InteractionCreate, InteractionResponse, InteractionUpdate
from app.repositories.interaction import interaction_repository
from app.repositories.customer import customer_repository


class InteractionService:
    """Müşteri Etkileşim iş mantığı katmanı"""
    
    def __init__(self):
        self.repository = interaction_repository
        self.customer_repository = customer_repository
    
    def create_interaction(self, interaction_data: InteractionCreate) -> InteractionResponse:
        """Yeni etkileşim oluştur"""
        
        # Müşteri kontrolü
        customer = self.customer_repository.get_by_id(interaction_data.customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {interaction_data.customer_id})"
            )
        
        # Etkileşim oluştur
        interaction = CustomerInteraction(
            id=None,
            customer_id=interaction_data.customer_id,
            interaction_type=interaction_data.interaction_type,
            subject=interaction_data.subject,
            description=interaction_data.description,
            interaction_date=interaction_data.interaction_date,
            duration_minutes=interaction_data.duration_minutes,
            location=interaction_data.location,
            attendees=interaction_data.attendees,
            outcome=interaction_data.outcome,
            follow_up_required=interaction_data.follow_up_required,
            follow_up_date=interaction_data.follow_up_date,
            created_by=interaction_data.created_by
        )
        
        created_interaction = self.repository.create(interaction)
        return self._to_response(created_interaction)
    
    def get_all_interactions(self) -> List[InteractionResponse]:
        """Tüm etkileşimleri listele"""
        interactions = self.repository.get_all()
        return [self._to_response(interaction) for interaction in interactions]
    
    def get_interaction_by_id(self, interaction_id: int) -> InteractionResponse:
        """ID'ye göre etkileşim getir"""
        interaction = self.repository.get_by_id(interaction_id)
        if not interaction:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Etkileşim bulunamadı (ID: {interaction_id})"
            )
        return self._to_response(interaction)
    
    def get_interactions_by_customer(self, customer_id: int) -> List[InteractionResponse]:
        """Müşteriye ait tüm etkileşimleri getir"""
        # Müşteri kontrolü
        customer = self.customer_repository.get_by_id(customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Müşteri bulunamadı (ID: {customer_id})"
            )
        
        interactions = self.repository.get_by_customer_id(customer_id)
        return [self._to_response(interaction) for interaction in interactions]
    
    def get_interactions_by_type(self, interaction_type: InteractionType) -> List[InteractionResponse]:
        """Etkileşim tipine göre getir"""
        interactions = self.repository.get_by_type(interaction_type)
        return [self._to_response(interaction) for interaction in interactions]
    
    def get_interactions_requiring_followup(self) -> List[InteractionResponse]:
        """Takip gerektiren etkileşimleri getir"""
        interactions = self.repository.get_requiring_followup()
        return [self._to_response(interaction) for interaction in interactions]
    
    def update_interaction(self, interaction_id: int, interaction_data: InteractionUpdate) -> InteractionResponse:
        """Etkileşim güncelle"""
        # Mevcut etkileşimi kontrol et
        existing_interaction = self.repository.get_by_id(interaction_id)
        if not existing_interaction:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Etkileşim bulunamadı (ID: {interaction_id})"
            )
        
        # Sadece gönderilen alanları güncelle
        updated_interaction = CustomerInteraction(
            id=interaction_id,
            customer_id=existing_interaction.customer_id,
            interaction_type=interaction_data.interaction_type if interaction_data.interaction_type else existing_interaction.interaction_type,
            subject=interaction_data.subject if interaction_data.subject else existing_interaction.subject,
            description=interaction_data.description if interaction_data.description else existing_interaction.description,
            interaction_date=interaction_data.interaction_date if interaction_data.interaction_date else existing_interaction.interaction_date,
            duration_minutes=interaction_data.duration_minutes if interaction_data.duration_minutes else existing_interaction.duration_minutes,
            location=interaction_data.location if interaction_data.location else existing_interaction.location,
            attendees=interaction_data.attendees if interaction_data.attendees else existing_interaction.attendees,
            outcome=interaction_data.outcome if interaction_data.outcome else existing_interaction.outcome,
            follow_up_required=interaction_data.follow_up_required if interaction_data.follow_up_required is not None else existing_interaction.follow_up_required,
            follow_up_date=interaction_data.follow_up_date if interaction_data.follow_up_date else existing_interaction.follow_up_date,
            created_by=existing_interaction.created_by,
            created_at=existing_interaction.created_at
        )
        
        self.repository.update(interaction_id, updated_interaction)
        return self._to_response(updated_interaction)
    
    def delete_interaction(self, interaction_id: int) -> bool:
        """Etkileşim sil"""
        interaction = self.repository.get_by_id(interaction_id)
        if not interaction:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Etkileşim bulunamadı (ID: {interaction_id})"
            )
        return self.repository.delete(interaction_id)
    
    def get_interaction_count(self) -> int:
        """Toplam etkileşim sayısı"""
        return self.repository.count()
    
    def get_customer_interaction_count(self, customer_id: int) -> int:
        """Müşteri bazında etkileşim sayısı"""
        return self.repository.count_by_customer(customer_id)
    
    def _to_response(self, interaction: CustomerInteraction) -> InteractionResponse:
        """Model'i Response Schema'ya dönüştür"""
        return InteractionResponse(
            id=interaction.id,
            customer_id=interaction.customer_id,
            interaction_type=interaction.interaction_type,
            subject=interaction.subject,
            description=interaction.description,
            interaction_date=interaction.interaction_date,
            duration_minutes=interaction.duration_minutes,
            location=interaction.location,
            attendees=interaction.attendees,
            outcome=interaction.outcome,
            follow_up_required=interaction.follow_up_required,
            follow_up_date=interaction.follow_up_date,
            created_by=interaction.created_by,
            created_at=interaction.created_at,
            updated_at=interaction.updated_at
        )


# Singleton instance
interaction_service = InteractionService()
