"""In-Memory Account Manager Repository"""
from typing import List, Optional
from app.models.account_manager import AccountManager


class AccountManagerRepository:
    """Müşteri Sorumlusu veri erişim katmanı (In-Memory)"""
    
    def __init__(self):
        self._account_managers: dict[int, AccountManager] = {}
        self._next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Fake account manager verileri oluştur"""
        fake_managers = [
            AccountManager(id=None, first_name="Ayşe", last_name="Kara"),
            AccountManager(id=None, first_name="Mehmet", last_name="Çelik"),
            AccountManager(id=None, first_name="Zeynep", last_name="Aydın"),
            AccountManager(id=None, first_name="Burak", last_name="Öztürk"),
            AccountManager(id=None, first_name="Elif", last_name="Şahin")
        ]
        
        for manager in fake_managers:
            self.create(manager)
    
    def create(self, manager: AccountManager) -> AccountManager:
        """Yeni account manager oluştur"""
        manager.id = self._next_id
        self._account_managers[self._next_id] = manager
        self._next_id += 1
        return manager
    
    def get_all(self) -> List[AccountManager]:
        """Tüm account manager'ları getir"""
        return list(self._account_managers.values())
    
    def get_by_id(self, manager_id: int) -> Optional[AccountManager]:
        """ID'ye göre account manager getir"""
        return self._account_managers.get(manager_id)
    
    def count(self) -> int:
        """Toplam account manager sayısı"""
        return len(self._account_managers)


# Singleton instance
account_manager_repository = AccountManagerRepository()
