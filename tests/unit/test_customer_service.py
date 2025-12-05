"""Unit Tests for Customer Service"""
import pytest
from datetime import date
from unittest.mock import Mock, MagicMock, patch
from fastapi import HTTPException
from app.models.customer import IndividualCustomer
from app.models.account_manager import AccountManager
from app.schemas.customer import CustomerCreate, CustomerUpdate
from app.services.customer import CustomerService


@pytest.fixture
def mock_customer_repository():
    """Create a mock customer repository"""
    return Mock()


@pytest.fixture
def mock_account_manager_repository():
    """Create a mock account manager repository"""
    return Mock()


@pytest.fixture
def service(mock_customer_repository):
    """Create a CustomerService instance with mock repository"""
    service = CustomerService()
    service.repository = mock_customer_repository
    return service


@pytest.fixture
def sample_customer_create():
    """Create sample CustomerCreate schema"""
    return CustomerCreate(
        first_name="Test",
        last_name="User",
        email="test@example.com",
        password="password123",
        nat_id="12345678901",
        father_name="Test Father",
        birth_date=date(1990, 1, 1),
        account_manager_id=1
    )


@pytest.fixture
def sample_customer_model():
    """Create sample IndividualCustomer model"""
    return IndividualCustomer(
        id=1,
        first_name="Test",
        last_name="User",
        email="test@example.com",
        password="hashed_password123",
        nat_id="12345678901",
        father_name="Test Father",
        birth_date=date(1990, 1, 1),
        account_manager_id=1
    )


@pytest.fixture
def sample_account_manager():
    """Create sample AccountManager"""
    return AccountManager(
        id=1,
        first_name="Ayşe",
        last_name="Kara"
    )


class TestCustomerServiceCreate:
    """Test cases for CustomerService.create_customer"""
    
    @patch('app.services.customer.account_manager_repository')
    def test_create_customer_success(
        self, 
        mock_am_repo, 
        service, 
        mock_customer_repository, 
        sample_customer_create,
        sample_account_manager
    ):
        """Test successfully creating a customer"""
        # Setup mocks
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = None
        mock_am_repo.get_by_id.return_value = sample_account_manager
        
        created_customer = IndividualCustomer(
            id=1,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="hashed_password123",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        mock_customer_repository.create.return_value = created_customer
        
        # Execute
        result = service.create_customer(sample_customer_create)
        
        # Assert
        assert result.first_name == "Test"
        assert result.email == "test@example.com"
        assert result.account_manager.first_name == "Ayşe"
        mock_customer_repository.get_by_email.assert_called_once_with("test@example.com")
        mock_customer_repository.get_by_nat_id.assert_called_once_with("12345678901")
        mock_customer_repository.create.assert_called_once()
    
    @patch('app.services.customer.account_manager_repository')
    def test_create_customer_duplicate_email(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_create,
        sample_customer_model
    ):
        """Test creating customer with duplicate email raises exception"""
        # Setup mocks
        mock_customer_repository.get_by_email.return_value = sample_customer_model
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.create_customer(sample_customer_create)
        
        assert exc_info.value.status_code == 400
        assert "Bu email adresi zaten kayıtlı" in exc_info.value.detail
        mock_customer_repository.create.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_create_customer_duplicate_nat_id(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_create,
        sample_customer_model
    ):
        """Test creating customer with duplicate nat_id raises exception"""
        # Setup mocks
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = sample_customer_model
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.create_customer(sample_customer_create)
        
        assert exc_info.value.status_code == 400
        assert "Bu TC Kimlik No zaten kayıtlı" in exc_info.value.detail
        mock_customer_repository.create.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_create_customer_invalid_account_manager(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_create
    ):
        """Test creating customer with invalid account manager ID"""
        # Setup mocks
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = None
        mock_am_repo.get_by_id.return_value = None
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.create_customer(sample_customer_create)
        
        assert exc_info.value.status_code == 400
        assert "Müşteri sorumlusu bulunamadı" in exc_info.value.detail
        mock_customer_repository.create.assert_not_called()
    
    def test_hash_password(self, service):
        """Test password hashing"""
        password = "mypassword"
        hashed = service._hash_password(password)
        
        assert hashed == "hashed_mypassword"
        assert hashed != password


class TestCustomerServiceRead:
    """Test cases for CustomerService read operations"""
    
    @patch('app.services.customer.account_manager_repository')
    def test_get_all_customers(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model,
        sample_account_manager
    ):
        """Test getting all customers"""
        # Setup mocks
        mock_customer_repository.get_all.return_value = [sample_customer_model]
        mock_am_repo.get_by_id.return_value = sample_account_manager
        
        # Execute
        result = service.get_all_customers()
        
        # Assert
        assert len(result) == 1
        assert result[0].first_name == "Test"
        assert result[0].account_manager.full_name == "Ayşe Kara"
        mock_customer_repository.get_all.assert_called_once()
    
    def test_get_all_customers_empty(self, service, mock_customer_repository):
        """Test getting all customers when none exist"""
        # Setup mocks
        mock_customer_repository.get_all.return_value = []
        
        # Execute
        result = service.get_all_customers()
        
        # Assert
        assert len(result) == 0
        assert isinstance(result, list)
    
    @patch('app.services.customer.account_manager_repository')
    def test_get_customer_by_id_success(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model,
        sample_account_manager
    ):
        """Test getting customer by ID when it exists"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = sample_customer_model
        mock_am_repo.get_by_id.return_value = sample_account_manager
        
        # Execute
        result = service.get_customer_by_id(1)
        
        # Assert
        assert result.id == 1
        assert result.first_name == "Test"
        assert result.account_manager.first_name == "Ayşe"
        mock_customer_repository.get_by_id.assert_called_once_with(1)
    
    def test_get_customer_by_id_not_found(self, service, mock_customer_repository):
        """Test getting customer by ID when it doesn't exist"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = None
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.get_customer_by_id(9999)
        
        assert exc_info.value.status_code == 404
        assert "Müşteri bulunamadı" in exc_info.value.detail
    
    def test_get_customer_count(self, service, mock_customer_repository):
        """Test getting customer count"""
        # Setup mocks
        mock_customer_repository.count.return_value = 5
        
        # Execute
        result = service.get_customer_count()
        
        # Assert
        assert result == 5
        mock_customer_repository.count.assert_called_once()


class TestCustomerServiceUpdate:
    """Test cases for CustomerService.update_customer"""
    
    @patch('app.services.customer.account_manager_repository')
    def test_update_customer_success(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model,
        sample_account_manager
    ):
        """Test successfully updating a customer"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = sample_customer_model
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = None
        mock_am_repo.get_by_id.return_value = sample_account_manager
        mock_customer_repository.update.return_value = sample_customer_model
        
        update_data = CustomerUpdate(first_name="Updated")
        
        # Execute
        result = service.update_customer(1, update_data)
        
        # Assert
        assert result.id == 1
        mock_customer_repository.get_by_id.assert_called_with(1)
        mock_customer_repository.update.assert_called_once()
    
    def test_update_customer_not_found(self, service, mock_customer_repository):
        """Test updating customer that doesn't exist"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = None
        
        update_data = CustomerUpdate(first_name="Updated")
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.update_customer(9999, update_data)
        
        assert exc_info.value.status_code == 404
        assert "Müşteri bulunamadı" in exc_info.value.detail
        mock_customer_repository.update.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_update_customer_duplicate_email(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model
    ):
        """Test updating customer with duplicate email"""
        # Setup mocks
        existing_customer = IndividualCustomer(
            id=1,
            first_name="Test",
            last_name="User",
            email="old@example.com",
            password="hashed_password",
            nat_id="12345678901",
            father_name="Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        other_customer = IndividualCustomer(
            id=2,
            first_name="Other",
            last_name="User",
            email="new@example.com",
            password="hashed_password",
            nat_id="99999999999",
            father_name="Father",
            birth_date=date(1991, 1, 1),
            account_manager_id=1
        )
        
        mock_customer_repository.get_by_id.return_value = existing_customer
        mock_customer_repository.get_by_email.return_value = other_customer
        
        update_data = CustomerUpdate(email="new@example.com")
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.update_customer(1, update_data)
        
        assert exc_info.value.status_code == 400
        assert "Bu email adresi zaten kayıtlı" in exc_info.value.detail
        mock_customer_repository.update.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_update_customer_duplicate_nat_id(
        self,
        mock_am_repo,
        service,
        mock_customer_repository
    ):
        """Test updating customer with duplicate nat_id"""
        # Setup mocks
        existing_customer = IndividualCustomer(
            id=1,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="hashed_password",
            nat_id="11111111111",
            father_name="Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        other_customer = IndividualCustomer(
            id=2,
            first_name="Other",
            last_name="User",
            email="other@example.com",
            password="hashed_password",
            nat_id="22222222222",
            father_name="Father",
            birth_date=date(1991, 1, 1),
            account_manager_id=1
        )
        
        mock_customer_repository.get_by_id.return_value = existing_customer
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = other_customer
        
        update_data = CustomerUpdate(nat_id="22222222222")
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.update_customer(1, update_data)
        
        assert exc_info.value.status_code == 400
        assert "Bu TC Kimlik No zaten kayıtlı" in exc_info.value.detail
        mock_customer_repository.update.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_update_customer_invalid_account_manager(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model
    ):
        """Test updating customer with invalid account manager"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = sample_customer_model
        mock_customer_repository.get_by_email.return_value = None
        mock_customer_repository.get_by_nat_id.return_value = None
        mock_am_repo.get_by_id.return_value = None
        
        update_data = CustomerUpdate(account_manager_id=9999)
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.update_customer(1, update_data)
        
        assert exc_info.value.status_code == 400
        assert "Müşteri sorumlusu bulunamadı" in exc_info.value.detail
        mock_customer_repository.update.assert_not_called()
    
    @patch('app.services.customer.account_manager_repository')
    def test_update_customer_partial_update(
        self,
        mock_am_repo,
        service,
        mock_customer_repository,
        sample_customer_model,
        sample_account_manager
    ):
        """Test partial update (only some fields)"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = sample_customer_model
        mock_customer_repository.update.return_value = sample_customer_model
        mock_am_repo.get_by_id.return_value = sample_account_manager
        
        update_data = CustomerUpdate(first_name="NewName")
        
        # Execute
        result = service.update_customer(1, update_data)
        
        # Assert
        assert result is not None
        mock_customer_repository.update.assert_called_once()
        # Verify that update was called with customer that has updated first_name
        # but retains other fields


class TestCustomerServiceDelete:
    """Test cases for CustomerService.delete_customer"""
    
    def test_delete_customer_success(
        self,
        service,
        mock_customer_repository,
        sample_customer_model
    ):
        """Test successfully deleting a customer"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = sample_customer_model
        mock_customer_repository.delete.return_value = True
        
        # Execute
        result = service.delete_customer(1)
        
        # Assert
        assert result is True
        mock_customer_repository.get_by_id.assert_called_once_with(1)
        mock_customer_repository.delete.assert_called_once_with(1)
    
    def test_delete_customer_not_found(self, service, mock_customer_repository):
        """Test deleting customer that doesn't exist"""
        # Setup mocks
        mock_customer_repository.get_by_id.return_value = None
        
        # Execute & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.delete_customer(9999)
        
        assert exc_info.value.status_code == 404
        assert "Müşteri bulunamadı" in exc_info.value.detail
        mock_customer_repository.delete.assert_not_called()


class TestCustomerServiceHelpers:
    """Test cases for CustomerService helper methods"""
    
    @patch('app.services.customer.account_manager_repository')
    def test_to_response_with_account_manager(
        self,
        mock_am_repo,
        service,
        sample_customer_model,
        sample_account_manager
    ):
        """Test converting customer model to response with account manager"""
        # Setup mocks
        mock_am_repo.get_by_id.return_value = sample_account_manager
        
        # Execute
        result = service._to_response(sample_customer_model)
        
        # Assert
        assert result.id == 1
        assert result.first_name == "Test"
        assert result.email == "test@example.com"
        assert result.account_manager is not None
        assert result.account_manager.first_name == "Ayşe"
        assert result.account_manager.full_name == "Ayşe Kara"
        # Password should not be in response
        assert not hasattr(result, 'password')
    
    @patch('app.services.customer.account_manager_repository')
    def test_to_response_without_account_manager(
        self,
        mock_am_repo,
        service,
        sample_customer_model
    ):
        """Test converting customer model to response without account manager"""
        # Setup mocks
        mock_am_repo.get_by_id.return_value = None
        
        # Execute
        result = service._to_response(sample_customer_model)
        
        # Assert
        assert result.id == 1
        assert result.first_name == "Test"
        assert result.account_manager is None
