"""Unit Tests for Account Manager API Endpoints"""
import pytest
from unittest.mock import patch, Mock
from fastapi.testclient import TestClient
from app.main import app
from app.schemas.account_manager import AccountManagerResponse


client = TestClient(app)


@pytest.fixture
def sample_account_manager_response():
    """Create sample AccountManagerResponse"""
    return AccountManagerResponse(
        id=1,
        first_name="Ayşe",
        last_name="Kara",
        full_name="Ayşe Kara"
    )


class TestAccountManagerEndpoints:
    """Test cases for Account Manager endpoints"""
    
    @patch('app.api.v1.endpoints.account_managers.account_manager_service')
    def test_get_all_account_managers(self, mock_service, sample_account_manager_response):
        """Test getting all account managers (TS-024)"""
        # Setup mock
        manager2 = AccountManagerResponse(
            id=2,
            first_name="Mehmet",
            last_name="Çelik",
            full_name="Mehmet Çelik"
        )
        mock_service.get_all_account_managers.return_value = [
            sample_account_manager_response,
            manager2
        ]
        mock_service.get_account_manager_count.return_value = 2
        
        # Execute
        response = client.get("/api/v1/account-managers/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["message"] == "Müşteri sorumluları başarıyla getirildi"
        assert data["data"]["total"] == 2
        assert len(data["data"]["account_managers"]) == 2
        assert data["data"]["account_managers"][0]["first_name"] == "Ayşe"
        assert data["data"]["account_managers"][1]["first_name"] == "Mehmet"
    
    @patch('app.api.v1.endpoints.account_managers.account_manager_service')
    def test_get_all_account_managers_empty(self, mock_service):
        """Test getting all account managers when empty"""
        # Setup mock
        mock_service.get_all_account_managers.return_value = []
        mock_service.get_account_manager_count.return_value = 0
        
        # Execute
        response = client.get("/api/v1/account-managers/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["total"] == 0
        assert len(data["data"]["account_managers"]) == 0
    
    @patch('app.api.v1.endpoints.account_managers.account_manager_service')
    def test_account_manager_full_name_format(self, mock_service, sample_account_manager_response):
        """Test that full_name is in correct format (TS-025)"""
        # Setup mock
        mock_service.get_all_account_managers.return_value = [sample_account_manager_response]
        mock_service.get_account_manager_count.return_value = 1
        
        # Execute
        response = client.get("/api/v1/account-managers/")
        
        # Assert
        data = response.json()
        manager = data["data"]["account_managers"][0]
        assert manager["full_name"] == f"{manager['first_name']} {manager['last_name']}"
        assert manager["full_name"] == "Ayşe Kara"
    
    @patch('app.api.v1.endpoints.account_managers.account_manager_service')
    def test_account_manager_response_structure(self, mock_service, sample_account_manager_response):
        """Test that response contains all required fields"""
        # Setup mock
        mock_service.get_all_account_managers.return_value = [sample_account_manager_response]
        mock_service.get_account_manager_count.return_value = 1
        
        # Execute
        response = client.get("/api/v1/account-managers/")
        
        # Assert
        data = response.json()
        manager = data["data"]["account_managers"][0]
        assert "id" in manager
        assert "first_name" in manager
        assert "last_name" in manager
        assert "full_name" in manager
        assert isinstance(manager["id"], int)
        assert isinstance(manager["first_name"], str)
        assert isinstance(manager["last_name"], str)
        assert isinstance(manager["full_name"], str)
    
    @patch('app.api.v1.endpoints.account_managers.account_manager_service')
    def test_account_manager_response_format(self, mock_service, sample_account_manager_response):
        """Test standard response format for account managers"""
        # Setup mock
        mock_service.get_all_account_managers.return_value = [sample_account_manager_response]
        mock_service.get_account_manager_count.return_value = 1
        
        # Execute
        response = client.get("/api/v1/account-managers/")
        
        # Assert
        data = response.json()
        # Check standard response format
        assert "success" in data
        assert "message" in data
        assert "data" in data
        assert data["success"] is True
        assert isinstance(data["message"], str)
        assert isinstance(data["data"], dict)
        # Check data structure
        assert "account_managers" in data["data"]
        assert "total" in data["data"]
