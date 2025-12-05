"""Account Manager Business Service Layer"""
from typing import List
from app.schemas.account_manager import AccountManagerResponse
from app.repositories.account_manager import account_manager_repository


class AccountManagerService:
    """Account Manager iş mantığı katmanı"""
    
    def __init__(self):
        self.repository = account_manager_repository
    
    def get_all_account_managers(self) -> List[AccountManagerResponse]:
        """Tüm account manager'ları listele"""
        managers = self.repository.get_all()
        return [self._to_response(manager) for manager in managers]
    
    def get_account_manager_count(self) -> int:
        """Toplam account manager sayısı"""
        return self.repository.count()
    
    def _to_response(self, manager) -> AccountManagerResponse:
        """Model'i Response Schema'ya dönüştür"""
        return AccountManagerResponse(
            id=manager.id,
            first_name=manager.first_name,
            last_name=manager.last_name,
            full_name=f"{manager.first_name} {manager.last_name}"
        )


# Singleton instance
account_manager_service = AccountManagerService()
