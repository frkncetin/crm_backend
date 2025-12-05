"""Customer Interaction API Endpoints"""
from typing import List
from fastapi import APIRouter, HTTPException, status, Query
from app.schemas.interaction import InteractionCreate, InteractionResponse, InteractionUpdate, InteractionListResponse
from app.schemas.customer import MessageResponse
from app.services.interaction import interaction_service
from app.models.interaction import InteractionType


router = APIRouter(
    prefix="/interactions",
    tags=["Customer Interactions"]
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    summary="Yeni Etkileşim Oluştur",
    description="Müşteri ile yapılan etkileşimi kaydet (toplantı, arama, e-posta, vb.)"
)
async def create_interaction(interaction: InteractionCreate):
    """
    Yeni müşteri etkileşimi oluşturur.
    
    - **customer_id**: Müşteri ID'si
    - **interaction_type**: Etkileşim tipi (meeting, call, email, note, task, demo, visit, other)
    - **subject**: Konu
    - **description**: Açıklama (opsiyonel)
    - **interaction_date**: Etkileşim tarihi
    - **duration_minutes**: Süre (dakika) (opsiyonel)
    - **location**: Konum (opsiyonel)
    - **attendees**: Katılımcılar (opsiyonel)
    - **outcome**: Sonuç/Notlar (opsiyonel)
    - **follow_up_required**: Takip gerekli mi?
    - **follow_up_date**: Takip tarihi (opsiyonel)
    """
    created_interaction = interaction_service.create_interaction(interaction)
    return {
        "success": True,
        "message": "Etkileşim başarıyla oluşturuldu",
        "data": created_interaction
    }


@router.get(
    "/",
    summary="Tüm Etkileşimleri Listele",
    description="Sistemdeki tüm müşteri etkileşimlerini listeler"
)
async def get_interactions(
    interaction_type: InteractionType = Query(None, description="Etkileşim tipine göre filtrele")
):
    """
    Tüm etkileşimleri getirir. Opsiyonel olarak tipe göre filtrele yapılabilir.
    
    - **interaction_type**: Etkileşim tipi (opsiyonel filtre)
    """
    if interaction_type:
        interactions = interaction_service.get_interactions_by_type(interaction_type)
    else:
        interactions = interaction_service.get_all_interactions()
    
    total = len(interactions)
    
    return {
        "success": True,
        "message": "Etkileşimler başarıyla getirildi",
        "data": {
            "total": total,
            "interactions": interactions
        }
    }


@router.get(
    "/customer/{customer_id}",
    summary="Müşteri Etkileşim Geçmişi",
    description="Belirli bir müşterinin tüm etkileşim geçmişini getirir"
)
async def get_customer_interactions(customer_id: int):
    """
    Belirli bir müşterinin tüm etkileşimlerini getirir.
    
    - **customer_id**: Müşteri ID'si
    """
    interactions = interaction_service.get_interactions_by_customer(customer_id)
    total = len(interactions)
    
    return {
        "success": True,
        "message": f"Müşteri etkileşim geçmişi başarıyla getirildi (Müşteri ID: {customer_id})",
        "data": {
            "customer_id": customer_id,
            "total": total,
            "interactions": interactions
        }
    }


@router.get(
    "/followup",
    summary="Takip Gerektiren Etkileşimler",
    description="Takip tarihi olan etkileşimleri listeler"
)
async def get_followup_interactions():
    """
    Takip gerektiren (follow_up_required = True) etkileşimleri getirir.
    """
    interactions = interaction_service.get_interactions_requiring_followup()
    total = len(interactions)
    
    return {
        "success": True,
        "message": "Takip gerektiren etkileşimler başarıyla getirildi",
        "data": {
            "total": total,
            "interactions": interactions
        }
    }


@router.get(
    "/{interaction_id}",
    summary="Etkileşim Detayı",
    description="ID'ye göre etkileşim detaylarını getirir"
)
async def get_interaction(interaction_id: int):
    """
    Belirli bir etkileşimi ID'sine göre getirir.
    
    - **interaction_id**: Etkileşim ID'si
    """
    interaction = interaction_service.get_interaction_by_id(interaction_id)
    return {
        "success": True,
        "message": "Etkileşim detayları başarıyla getirildi",
        "data": interaction
    }


@router.put(
    "/{interaction_id}",
    status_code=status.HTTP_200_OK,
    summary="Etkileşim Güncelle",
    description="ID'ye göre etkileşim bilgilerini günceller"
)
async def update_interaction(interaction_id: int, interaction_data: InteractionUpdate):
    """
    Belirli bir etkileşimi ID'sine göre günceller.
    Sadece gönderilen alanlar güncellenir (partial update).
    
    - **interaction_id**: Güncellenecek etkileşim ID'si
    """
    updated_interaction = interaction_service.update_interaction(interaction_id, interaction_data)
    return {
        "success": True,
        "message": f"Etkileşim başarıyla güncellendi (ID: {interaction_id})",
        "data": updated_interaction
    }


@router.delete(
    "/{interaction_id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Etkileşim Sil",
    description="ID'ye göre etkileşimi sistemden siler"
)
async def delete_interaction(interaction_id: int) -> MessageResponse:
    """
    Belirli bir etkileşimi ID'sine göre siler.
    
    - **interaction_id**: Silinecek etkileşim ID'si
    """
    interaction_service.delete_interaction(interaction_id)
    return MessageResponse(
        success=True,
        message=f"Etkileşim başarıyla silindi (ID: {interaction_id})",
        data={"deleted_interaction_id": interaction_id}
    )
