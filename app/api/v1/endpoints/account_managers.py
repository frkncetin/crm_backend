"""Account Manager API Endpoints"""
from fastapi import APIRouter
from app.services.account_manager import account_manager_service


router = APIRouter(
    prefix="/account-managers",
    tags=["Account Managers"]
)


@router.get(
    "/",
    summary="Tüm Müşteri Sorumlularını Listele",
    description="Sistemdeki tüm müşteri sorumlularını (account manager) listeler"
)
async def get_account_managers():
    """
    Tüm account manager'ları getirir.
    """
    managers = account_manager_service.get_all_account_managers()
    total = account_manager_service.get_account_manager_count()
    
    return {
        "success": True,
        "message": "Müşteri sorumluları başarıyla getirildi",
        "data": {
            "total": total,
            "account_managers": managers
        }
    }
