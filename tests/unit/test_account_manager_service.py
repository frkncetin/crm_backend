"""Unit Tests for Account Manager Service"""
import pytest
from unittest.mock import Mock, patch
from app.models.account_manager import AccountManager
from app.services.account_manager import AccountManagerService


@pytest.fixture
def mock_repository():
    """Create a mock account manager repository"""
    return Mock()


@pytest.fixture
def service(mock_repository):
    """Create an AccountManagerService instance with mock repository"""
    service = AccountManagerService()
    service.repository = mock_repository
    return service


@pytest.fixture
def sample_account_manager():
    """Create sample AccountManager"""
    return AccountManager(
        id=1,
        first_name="Ayşe",
        last_name="Kara"
    )


class TestAccountManagerService:
    """Test cases for AccountManagerService"""
    
    def test_get_all_account_managers(self, service, mock_repository, sample_account_manager):
        """Test getting all account managers"""
        # Setup mocks
        manager2 = AccountManager(id=2, first_name="Mehmet", last_name="Çelik")
        mock_repository.get_all.return_value = [sample_account_manager, manager2]
        
        # Execute
        result = service.get_all_account_managers()
        
        # Assert
        assert len(result) == 2
        assert result[0].first_name == "Ayşe"
        assert result[0].last_name == "Kara"
        assert result[0].full_name == "Ayşe Kara"
        assert result[1].first_name == "Mehmet"
        assert result[1].full_name == "Mehmet Çelik"
        mock_repository.get_all.assert_called_once()
    
    def test_get_all_account_managers_empty(self, service, mock_repository):
        """Test getting all account managers when none exist"""
        # Setup mocks
        mock_repository.get_all.return_value = []
        
        # Execute
        result = service.get_all_account_managers()
        
        # Assert
        assert len(result) == 0
        assert isinstance(result, list)
        mock_repository.get_all.assert_called_once()
    
    def test_get_account_manager_count(self, service, mock_repository):
        """Test getting account manager count"""
        # Setup mocks
        mock_repository.count.return_value = 5
        
        # Execute
        result = service.get_account_manager_count()
        
        # Assert
        assert result == 5
        mock_repository.count.assert_called_once()
    
    def test_get_account_manager_count_zero(self, service, mock_repository):
        """Test getting account manager count when zero"""
        # Setup mocks
        mock_repository.count.return_value = 0
        
        # Execute
        result = service.get_account_manager_count()
        
        # Assert
        assert result == 0
    
    def test_to_response(self, service, sample_account_manager):
        """Test converting AccountManager model to response"""
        # Execute
        result = service._to_response(sample_account_manager)
        
        # Assert
        assert result.id == 1
        assert result.first_name == "Ayşe"
        assert result.last_name == "Kara"
        assert result.full_name == "Ayşe Kara"
    
    def test_to_response_full_name_generation(self, service):
        """Test that full_name is correctly generated from first and last name"""
        # Create manager with specific names
        manager = AccountManager(id=1, first_name="Test", last_name="Manager")
        
        # Execute
        result = service._to_response(manager)
        
        # Assert
        assert result.full_name == "Test Manager"
        assert result.full_name == f"{manager.first_name} {manager.last_name}"
    
    def test_get_all_preserves_order(self, service, mock_repository):
        """Test that get_all preserves the order from repository"""
        # Setup mocks - create multiple managers
        managers = [
            AccountManager(id=1, first_name="Ayşe", last_name="Kara"),
            AccountManager(id=2, first_name="Mehmet", last_name="Çelik"),
            AccountManager(id=3, first_name="Zeynep", last_name="Aydın"),
        ]
        mock_repository.get_all.return_value = managers
        
        # Execute
        result = service.get_all_account_managers()
        
        # Assert
        assert len(result) == 3
        assert result[0].first_name == "Ayşe"
        assert result[1].first_name == "Mehmet"
        assert result[2].first_name == "Zeynep"
    
    def test_service_uses_repository(self, mock_repository):
        """Test that service properly initializes with repository"""
        # Create service
        service = AccountManagerService()
        service.repository = mock_repository
        
        # Verify repository is set
        assert service.repository == mock_repository
    
    def test_multiple_calls_to_get_all(self, service, mock_repository, sample_account_manager):
        """Test multiple calls to get_all returns consistent results"""
        # Setup mocks
        mock_repository.get_all.return_value = [sample_account_manager]
        
        # Execute multiple times
        result1 = service.get_all_account_managers()
        result2 = service.get_all_account_managers()
        
        # Assert
        assert len(result1) == len(result2)
        assert result1[0].first_name == result2[0].first_name
        assert mock_repository.get_all.call_count == 2
