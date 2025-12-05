"""Customer API Endpoints"""
from typing import List
from fastapi import APIRouter, HTTPException, status
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerListResponse, MessageResponse, CustomerUpdate
from app.services.customer import customer_service


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    summary="Yeni Bireysel Müşteri Oluştur",
    description="Sisteme yeni bireysel müşteri ekler"
)
async def create_customer(customer: CustomerCreate):
    """
    Yeni bireysel müşteri oluşturur.
    
    - **first_name**: Müşteri adı
    - **last_name**: Müşteri soyadı
    - **email**: E-posta adresi (benzersiz olmalı)
    - **password**: Şifre (minimum 6 karakter)
    - **nat_id**: TC Kimlik No (11 haneli, benzersiz olmalı)
    - **father_name**: Baba adı
    - **birth_date**: Doğum tarihi
    """
    created_customer = customer_service.create_customer(customer)
    return {
        "success": True,
        "message": "Müşteri başarıyla oluşturuldu",
        "data": created_customer
    }


@router.get(
    "/",
    summary="Tüm Müşterileri Listele",
    description="Sistemdeki tüm bireysel müşterileri listeler"
)
async def get_customers():
    """
    Tüm bireysel müşterileri getirir.
    
    Returns:
        CustomerListResponse: Müşteri listesi ve toplam sayı
    """
    customers = customer_service.get_all_customers()
    total = customer_service.get_customer_count()
    
    return {
        "success": True,
        "message": "Müşteriler başarıyla getirildi",
        "total": total,
        "data": customers
    }


@router.get(
    "/active",
    summary="Aktif Müşterileri Listele",
    description="Sadece aktif durumda olan bireysel müşterileri listeler"
)
async def get_active_customers():
    """
    Sadece aktif bireysel müşterileri getirir (is_active = True).
    
    Returns:
        Aktif müşteri listesi ve toplam sayı
    """
    customers = customer_service.get_all_customers()
    active_customers = [c for c in customers if c.is_active]
    
    return {
        "success": True,
        "message": "Aktif müşteriler başarıyla getirildi",
        "total": len(active_customers),
        "data": active_customers
    }


@router.get(
    "/{customer_id}",
    summary="Müşteri Detayı",
    description="ID'ye göre müşteri detaylarını getirir"
)
async def get_customer(customer_id: int):
    """
    Belirli bir müşteriyi ID'sine göre getirir.
    
    - **customer_id**: Müşteri ID'si
    """
    customer = customer_service.get_customer_by_id(customer_id)
    return {
        "success": True,
        "message": "Müşteri bilgileri başarıyla getirildi",
        "data": customer
    }


@router.put(
    "/{customer_id}",
    status_code=status.HTTP_200_OK,
    summary="Müşteri Güncelle",
    description="ID'ye göre müşteri bilgilerini günceller"
)
async def update_customer(customer_id: int, customer_data: CustomerUpdate):
    """
    Belirli bir müşteriyi ID'sine göre günceller.
    Sadece gönderilen alanlar güncellenir (partial update).
    
    - **customer_id**: Güncellenecek müşteri ID'si
    - **first_name**: Müşteri adı (opsiyonel)
    - **last_name**: Müşteri soyadı (opsiyonel)
    - **email**: E-posta adresi (opsiyonel, benzersiz olmalı)
    - **password**: Şifre (opsiyonel, minimum 6 karakter)
    - **nat_id**: TC Kimlik No (opsiyonel, 11 haneli, benzersiz olmalı)
    - **father_name**: Baba adı (opsiyonel)
    - **birth_date**: Doğum tarihi (opsiyonel)
    """
    updated_customer = customer_service.update_customer(customer_id, customer_data)
    return {
        "success": True,
        "message": f"Müşteri başarıyla güncellendi (ID: {customer_id})",
        "data": updated_customer
    }


@router.delete(
    "/{customer_id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Müşteri Sil",
    description="ID'ye göre müşteriyi sistemden siler"
)
async def delete_customer(customer_id: int) -> MessageResponse:
    """
    Belirli bir müşteriyi ID'sine göre siler.
    
    - **customer_id**: Silinecek müşteri ID'si
    """
    customer_service.delete_customer(customer_id)
    return MessageResponse(
        success=True,
        message=f"Müşteri başarıyla silindi (ID: {customer_id})",
        data={"deleted_customer_id": customer_id}
    )


@router.patch(
    "/{customer_id}/deactivate",
    status_code=status.HTTP_200_OK,
    summary="Müşteriyi Pasife Al",
    description="Müşteriyi silmeden pasif duruma getirir"
)
async def deactivate_customer(customer_id: int):
    """
    Müşteriyi pasife alır (is_active = False).
    Müşteri kaydı silinmez, sadece pasif duruma gelir.
    
    - **customer_id**: Pasife alınacak müşteri ID'si
    """
    customer = customer_service.deactivate_customer(customer_id)
    return {
        "success": True,
        "message": f"Müşteri başarıyla pasife alındı (ID: {customer_id})",
        "data": customer
    }


@router.patch(
    "/{customer_id}/activate",
    status_code=status.HTTP_200_OK,
    summary="Müşteriyi Aktif Et",
    description="Pasif müşteriyi tekrar aktif duruma getirir"
)
async def activate_customer(customer_id: int):
    """
    Müşteriyi aktif eder (is_active = True).
    
    - **customer_id**: Aktif edilecek müşteri ID'si
    """
    customer = customer_service.activate_customer(customer_id)
    return {
        "success": True,
        "message": f"Müşteri başarıyla aktif edildi (ID: {customer_id})",
        "data": customer
    }
