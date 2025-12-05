"""Unit Tests for Customer API Endpoints"""
import pytest
from datetime import date
from unittest.mock import patch, Mock
from fastapi import HTTPException
from fastapi.testclient import TestClient
from app.main import app
from app.schemas.customer import CustomerResponse, AccountManagerInfo


client = TestClient(app)


@pytest.fixture
def mock_customer_service():
    """Create a mock customer service"""
    return Mock()


@pytest.fixture
def sample_customer_response():
    """Create sample CustomerResponse"""
    return CustomerResponse(
        id=1,
        first_name="Test",
        last_name="User",
        email="test@example.com",
        nat_id="12345678901",
        father_name="Test Father",
        birth_date=date(1990, 1, 1),
        account_manager=AccountManagerInfo(
            id=1,
            first_name="Ayşe",
            last_name="Kara",
            full_name="Ayşe Kara"
        )
    )


class TestCustomerEndpointsCreate:
    """Test cases for POST /api/v1/customers/"""
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_create_customer_success(self, mock_service, sample_customer_response):
        """Test successfully creating a customer (TS-001)"""
        # Setup mock
        mock_service.create_customer.return_value = sample_customer_response
        
        # Request data
        customer_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 1
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert data["message"] == "Müşteri başarıyla oluşturuldu"
        assert data["data"]["first_name"] == "Test"
        assert data["data"]["email"] == "test@example.com"
        assert "password" not in data["data"]
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_create_customer_duplicate_email(self, mock_service):
        """Test creating customer with duplicate email (TS-002)"""
        # Setup mock to raise exception
        mock_service.create_customer.side_effect = HTTPException(
            status_code=400,
            detail="Bu email adresi zaten kayıtlı"
        )
        
        customer_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "duplicate@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 1
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 400
        assert "Bu email adresi zaten kayıtlı" in response.json()["detail"]
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_create_customer_duplicate_nat_id(self, mock_service):
        """Test creating customer with duplicate nat_id (TS-003)"""
        # Setup mock to raise exception
        mock_service.create_customer.side_effect = HTTPException(
            status_code=400,
            detail="Bu TC Kimlik No zaten kayıtlı"
        )
        
        customer_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 1
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 400
        assert "Bu TC Kimlik No zaten kayıtlı" in response.json()["detail"]
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_create_customer_invalid_account_manager(self, mock_service):
        """Test creating customer with invalid account manager (TS-004)"""
        # Setup mock to raise exception
        mock_service.create_customer.side_effect = HTTPException(
            status_code=400,
            detail="Müşteri sorumlusu bulunamadı"
        )
        
        customer_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 9999
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 400
        assert "Müşteri sorumlusu bulunamadı" in response.json()["detail"]
    
    def test_create_customer_invalid_email_format(self):
        """Test creating customer with invalid email format (TS-005)"""
        customer_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "invalidemail",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 1
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_create_customer_missing_required_field(self):
        """Test creating customer with missing required field (TS-006)"""
        customer_data = {
            "last_name": "User",
            "email": "test@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-01-01",
            "account_manager_id": 1
        }
        
        # Execute
        response = client.post("/api/v1/customers/", json=customer_data)
        
        # Assert
        assert response.status_code == 422


class TestCustomerEndpointsRead:
    """Test cases for GET /api/v1/customers/"""
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_get_all_customers(self, mock_service, sample_customer_response):
        """Test getting all customers (TS-010)"""
        # Setup mock
        mock_service.get_all_customers.return_value = [sample_customer_response]
        mock_service.get_customer_count.return_value = 1
        
        # Execute
        response = client.get("/api/v1/customers/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["message"] == "Müşteriler başarıyla getirildi"
        assert data["data"]["total"] == 1
        assert len(data["data"]["customers"]) == 1
        assert "password" not in str(data["data"])
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_get_all_customers_empty(self, mock_service):
        """Test getting all customers when empty (TS-011)"""
        # Setup mock
        mock_service.get_all_customers.return_value = []
        mock_service.get_customer_count.return_value = 0
        
        # Execute
        response = client.get("/api/v1/customers/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["total"] == 0
        assert len(data["data"]["customers"]) == 0
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_get_customer_by_id_success(self, mock_service, sample_customer_response):
        """Test getting customer by ID (TS-012)"""
        # Setup mock
        mock_service.get_customer_by_id.return_value = sample_customer_response
        
        # Execute
        response = client.get("/api/v1/customers/1")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["message"] == "Müşteri bilgileri başarıyla getirildi"
        assert data["data"]["id"] == 1
        assert data["data"]["first_name"] == "Test"
        assert data["data"]["account_manager"]["first_name"] == "Ayşe"
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_get_customer_by_id_not_found(self, mock_service):
        """Test getting customer by ID when not found (TS-013)"""
        # Setup mock to raise exception
        mock_service.get_customer_by_id.side_effect = HTTPException(
            status_code=404,
            detail="Müşteri bulunamadı (ID: 9999)"
        )
        
        # Execute
        response = client.get("/api/v1/customers/9999")
        
        # Assert
        assert response.status_code == 404
        assert "Müşteri bulunamadı" in response.json()["detail"]


class TestCustomerEndpointsUpdate:
    """Test cases for PUT /api/v1/customers/{id}"""
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_update_customer_success(self, mock_service, sample_customer_response):
        """Test successfully updating a customer (TS-014)"""
        # Setup mock
        updated_response = CustomerResponse(
            id=1,
            first_name="Updated",
            last_name="Name",
            email="updated@example.com",
            nat_id="99999999999",
            father_name="Updated Father",
            birth_date=date(1985, 10, 20),
            account_manager=AccountManagerInfo(
                id=2,
                first_name="Mehmet",
                last_name="Çelik",
                full_name="Mehmet Çelik"
            )
        )
        mock_service.update_customer.return_value = updated_response
        
        update_data = {
            "first_name": "Updated",
            "last_name": "Name",
            "email": "updated@example.com",
            "nat_id": "99999999999",
            "father_name": "Updated Father",
            "birth_date": "1985-10-20",
            "account_manager_id": 2
        }
        
        # Execute
        response = client.put("/api/v1/customers/1", json=update_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "başarıyla güncellendi" in data["message"]
        assert data["data"]["first_name"] == "Updated"
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_update_customer_partial(self, mock_service, sample_customer_response):
        """Test partial update of customer (TS-015)"""
        # Setup mock
        mock_service.update_customer.return_value = sample_customer_response
        
        update_data = {
            "first_name": "NewName"
        }
        
        # Execute
        response = client.put("/api/v1/customers/1", json=update_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_update_customer_not_found(self, mock_service):
        """Test updating customer that doesn't exist (TS-019)"""
        # Setup mock to raise exception
        mock_service.update_customer.side_effect = HTTPException(
            status_code=404,
            detail="Müşteri bulunamadı"
        )
        
        update_data = {"first_name": "Updated"}
        
        # Execute
        response = client.put("/api/v1/customers/9999", json=update_data)
        
        # Assert
        assert response.status_code == 404
        assert "Müşteri bulunamadı" in response.json()["detail"]
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_update_customer_empty_body(self, mock_service, sample_customer_response):
        """Test updating customer with empty body (TS-020)"""
        # Setup mock
        mock_service.update_customer.return_value = sample_customer_response
        
        # Execute
        response = client.put("/api/v1/customers/1", json={})
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True


class TestCustomerEndpointsDelete:
    """Test cases for DELETE /api/v1/customers/{id}"""
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_delete_customer_success(self, mock_service):
        """Test successfully deleting a customer (TS-021)"""
        # Setup mock
        mock_service.delete_customer.return_value = True
        
        # Execute
        response = client.delete("/api/v1/customers/1")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "başarıyla silindi" in data["message"]
        assert data["data"]["deleted_customer_id"] == 1
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_delete_customer_not_found(self, mock_service):
        """Test deleting customer that doesn't exist (TS-022)"""
        # Setup mock to raise exception
        mock_service.delete_customer.side_effect = HTTPException(
            status_code=404,
            detail="Müşteri bulunamadı (ID: 9999)"
        )
        
        # Execute
        response = client.delete("/api/v1/customers/9999")
        
        # Assert
        assert response.status_code == 404
        assert "Müşteri bulunamadı" in response.json()["detail"]


class TestResponseFormat:
    """Test cases for API response format (FR-009)"""
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_success_response_format(self, mock_service, sample_customer_response):
        """Test successful response format (TS-031)"""
        # Setup mock
        mock_service.get_all_customers.return_value = [sample_customer_response]
        mock_service.get_customer_count.return_value = 1
        
        # Execute
        response = client.get("/api/v1/customers/")
        
        # Assert
        data = response.json()
        assert "success" in data
        assert "message" in data
        assert "data" in data
        assert isinstance(data["success"], bool)
        assert isinstance(data["message"], str)
        assert isinstance(data["data"], dict)
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_error_response_format(self, mock_service):
        """Test error response format (TS-032)"""
        # Setup mock to raise exception
        mock_service.get_customer_by_id.side_effect = HTTPException(
            status_code=404,
            detail="Müşteri bulunamadı (ID: 9999)"
        )
        
        # Execute
        response = client.get("/api/v1/customers/9999")
        
        # Assert
        data = response.json()
        assert "detail" in data
        assert isinstance(data["detail"], str)
    
    @patch('app.api.v1.endpoints.customers.customer_service')
    def test_password_not_in_response(self, mock_service, sample_customer_response):
        """Test that password is never in response (TS-026)"""
        # Setup mock
        mock_service.get_customer_by_id.return_value = sample_customer_response
        
        # Execute
        response = client.get("/api/v1/customers/1")
        
        # Assert
        data = response.json()
        assert "password" not in str(data)
        assert "password" not in data["data"]
