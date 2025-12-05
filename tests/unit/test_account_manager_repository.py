"""Unit Tests for Account Manager Repository"""
import pytest
from app.models.account_manager import AccountManager
from app.repositories.account_manager import AccountManagerRepository


@pytest.fixture
def repository():
    """Create a fresh repository instance for each test"""
    repo = AccountManagerRepository()
    # Clear existing data
    repo._account_managers.clear()
    repo._next_id = 1
    return repo


@pytest.fixture
def sample_manager():
    """Create a sample account manager for testing"""
    return AccountManager(
        id=None,
        first_name="Test",
        last_name="Manager"
    )


class TestAccountManagerRepository:
    """Test cases for AccountManagerRepository"""
    
    def test_create_account_manager(self, repository, sample_manager):
        """Test creating a new account manager"""
        created = repository.create(sample_manager)
        
        assert created.id == 1
        assert created.first_name == "Test"
        assert created.last_name == "Manager"
        assert repository.count() == 1
    
    def test_create_multiple_account_managers(self, repository):
        """Test creating multiple account managers increments IDs"""
        manager1 = AccountManager(id=None, first_name="First", last_name="Manager")
        manager2 = AccountManager(id=None, first_name="Second", last_name="Manager")
        
        created1 = repository.create(manager1)
        created2 = repository.create(manager2)
        
        assert created1.id == 1
        assert created2.id == 2
        assert repository.count() == 2
    
    def test_get_all_account_managers(self, repository, sample_manager):
        """Test retrieving all account managers"""
        repository.create(sample_manager)
        
        managers = repository.get_all()
        
        assert len(managers) == 1
        assert managers[0].first_name == "Test"
        assert managers[0].last_name == "Manager"
    
    def test_get_all_account_managers_empty(self, repository):
        """Test retrieving all account managers when repository is empty"""
        managers = repository.get_all()
        
        assert len(managers) == 0
        assert isinstance(managers, list)
    
    def test_get_by_id_existing(self, repository, sample_manager):
        """Test retrieving account manager by ID when it exists"""
        created = repository.create(sample_manager)
        
        found = repository.get_by_id(created.id)
        
        assert found is not None
        assert found.id == created.id
        assert found.first_name == "Test"
        assert found.last_name == "Manager"
    
    def test_get_by_id_non_existing(self, repository):
        """Test retrieving account manager by ID when it doesn't exist"""
        found = repository.get_by_id(9999)
        
        assert found is None
    
    def test_count_empty(self, repository):
        """Test count when repository is empty"""
        assert repository.count() == 0
    
    def test_count_with_managers(self, repository):
        """Test count with multiple account managers"""
        for i in range(5):
            manager = AccountManager(
                id=None,
                first_name=f"Manager{i}",
                last_name=f"Last{i}"
            )
            repository.create(manager)
        
        assert repository.count() == 5
    
    def test_initialize_fake_data(self):
        """Test that fake data is initialized on repository creation"""
        repo = AccountManagerRepository()
        
        assert repo.count() == 5
        
        # Check first account manager
        manager = repo.get_by_id(1)
        assert manager is not None
        assert manager.first_name == "Ayşe"
        assert manager.last_name == "Kara"
    
    def test_fake_data_content(self):
        """Test that all fake account managers are initialized correctly"""
        repo = AccountManagerRepository()
        
        expected_managers = [
            ("Ayşe", "Kara"),
            ("Mehmet", "Çelik"),
            ("Zeynep", "Aydın"),
            ("Burak", "Öztürk"),
            ("Elif", "Şahin")
        ]
        
        for i, (first_name, last_name) in enumerate(expected_managers, start=1):
            manager = repo.get_by_id(i)
            assert manager is not None
            assert manager.first_name == first_name
            assert manager.last_name == last_name
    
    def test_get_all_returns_correct_count(self, repository):
        """Test that get_all returns the same count as count method"""
        for i in range(3):
            manager = AccountManager(
                id=None,
                first_name=f"Manager{i}",
                last_name=f"Last{i}"
            )
            repository.create(manager)
        
        all_managers = repository.get_all()
        
        assert len(all_managers) == repository.count()
        assert len(all_managers) == 3
