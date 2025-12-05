"""Unit Tests for Data Models"""
import pytest
from datetime import date
from pydantic import ValidationError
from app.models.customer import IndividualCustomer
from app.models.account_manager import AccountManager
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse, AccountManagerInfo
from app.schemas.account_manager import AccountManagerResponse


class TestIndividualCustomerModel:
    """Test cases for IndividualCustomer model"""
    
    def test_create_valid_customer(self):
        """Test creating a valid customer"""
        customer = IndividualCustomer(
            id=1,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="hashed_password",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        assert customer.id == 1
        assert customer.first_name == "Test"
        assert customer.email == "test@example.com"
        assert customer.nat_id == "12345678901"
    
    def test_customer_with_none_id(self):
        """Test creating customer with None ID"""
        customer = IndividualCustomer(
            id=None,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="hashed_password",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        assert customer.id is None
        assert customer.first_name == "Test"


class TestAccountManagerModel:
    """Test cases for AccountManager model"""
    
    def test_create_valid_account_manager(self):
        """Test creating a valid account manager"""
        manager = AccountManager(
            id=1,
            first_name="Ayşe",
            last_name="Kara"
        )
        
        assert manager.id == 1
        assert manager.first_name == "Ayşe"
        assert manager.last_name == "Kara"
    
    def test_account_manager_with_none_id(self):
        """Test creating account manager with None ID"""
        manager = AccountManager(
            id=None,
            first_name="Test",
            last_name="Manager"
        )
        
        assert manager.id is None
        assert manager.first_name == "Test"


class TestCustomerCreateSchema:
    """Test cases for CustomerCreate schema validation"""
    
    def test_valid_customer_create(self):
        """Test valid customer creation data"""
        data = CustomerCreate(
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="password123",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        assert data.first_name == "Test"
        assert data.email == "test@example.com"
        assert data.nat_id == "12345678901"
    
    def test_customer_create_min_length_first_name(self):
        """Test first_name minimum length validation (TS-007)"""
        with pytest.raises(ValidationError) as exc_info:
            CustomerCreate(
                first_name="A",
                last_name="User",
                email="test@example.com",
                password="password123",
                nat_id="12345678901",
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
        
        assert "first_name" in str(exc_info.value)
    
    def test_customer_create_max_length_first_name(self):
        """Test first_name maximum length validation"""
        with pytest.raises(ValidationError):
            CustomerCreate(
                first_name="A" * 51,
                last_name="User",
                email="test@example.com",
                password="password123",
                nat_id="12345678901",
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
    
    def test_customer_create_invalid_email(self):
        """Test invalid email format validation (TS-005)"""
        with pytest.raises(ValidationError):
            CustomerCreate(
                first_name="Test",
                last_name="User",
                email="invalidemail",
                password="password123",
                nat_id="12345678901",
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
    
    def test_customer_create_nat_id_length(self):
        """Test nat_id length validation (TS-008)"""
        with pytest.raises(ValidationError):
            CustomerCreate(
                first_name="Test",
                last_name="User",
                email="test@example.com",
                password="password123",
                nat_id="123456789",  # Only 9 characters
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
    
    def test_customer_create_password_min_length(self):
        """Test password minimum length validation"""
        with pytest.raises(ValidationError):
            CustomerCreate(
                first_name="Test",
                last_name="User",
                email="test@example.com",
                password="12345",  # Only 5 characters
                nat_id="12345678901",
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
    
    def test_customer_create_missing_required_field(self):
        """Test missing required field validation (TS-006)"""
        with pytest.raises(ValidationError):
            CustomerCreate(
                # Missing first_name
                last_name="User",
                email="test@example.com",
                password="password123",
                nat_id="12345678901",
                father_name="Test Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )


class TestCustomerUpdateSchema:
    """Test cases for CustomerUpdate schema"""
    
    def test_valid_customer_update_all_fields(self):
        """Test valid customer update with all fields"""
        data = CustomerUpdate(
            first_name="Updated",
            last_name="Name",
            email="updated@example.com",
            password="newpassword",
            nat_id="99999999999",
            father_name="New Father",
            birth_date=date(1995, 5, 5),
            account_manager_id=2
        )
        
        assert data.first_name == "Updated"
        assert data.email == "updated@example.com"
    
    def test_customer_update_partial(self):
        """Test partial customer update (TS-015)"""
        data = CustomerUpdate(first_name="NewName")
        
        assert data.first_name == "NewName"
        assert data.last_name is None
        assert data.email is None
    
    def test_customer_update_empty(self):
        """Test empty customer update (TS-020)"""
        data = CustomerUpdate()
        
        assert data.first_name is None
        assert data.last_name is None
        assert data.email is None


class TestCustomerResponseSchema:
    """Test cases for CustomerResponse schema"""
    
    def test_customer_response_with_account_manager(self):
        """Test customer response with account manager info"""
        response = CustomerResponse(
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
        
        assert response.id == 1
        assert response.account_manager.first_name == "Ayşe"
        assert response.account_manager.full_name == "Ayşe Kara"
    
    def test_customer_response_without_account_manager(self):
        """Test customer response without account manager"""
        response = CustomerResponse(
            id=1,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager=None
        )
        
        assert response.id == 1
        assert response.account_manager is None
    
    def test_customer_response_no_password_field(self):
        """Test that password is not in response schema (TS-026)"""
        response = CustomerResponse(
            id=1,
            first_name="Test",
            last_name="User",
            email="test@example.com",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 1, 1),
            account_manager=None
        )
        
        # Verify password field doesn't exist in response
        assert not hasattr(response, 'password')


class TestAccountManagerResponseSchema:
    """Test cases for AccountManagerResponse schema"""
    
    def test_account_manager_response(self):
        """Test account manager response"""
        response = AccountManagerResponse(
            id=1,
            first_name="Ayşe",
            last_name="Kara",
            full_name="Ayşe Kara"
        )
        
        assert response.id == 1
        assert response.first_name == "Ayşe"
        assert response.last_name == "Kara"
        assert response.full_name == "Ayşe Kara"
    
    def test_account_manager_info(self):
        """Test AccountManagerInfo nested schema"""
        info = AccountManagerInfo(
            id=1,
            first_name="Mehmet",
            last_name="Çelik",
            full_name="Mehmet Çelik"
        )
        
        assert info.id == 1
        assert info.full_name == "Mehmet Çelik"


class TestDateValidation:
    """Test cases for date field validation"""
    
    def test_valid_birth_date(self):
        """Test valid birth date"""
        customer = CustomerCreate(
            first_name="Test",
            last_name="User",
            email="test@example.com",
            password="password123",
            nat_id="12345678901",
            father_name="Test Father",
            birth_date=date(1990, 5, 15),
            account_manager_id=1
        )
        
        assert customer.birth_date == date(1990, 5, 15)
    
    def test_birth_date_as_string_conversion(self):
        """Test birth date string conversion"""
        # When using JSON, dates come as strings
        # Pydantic should handle the conversion
        data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "password": "password123",
            "nat_id": "12345678901",
            "father_name": "Test Father",
            "birth_date": "1990-05-15",
            "account_manager_id": 1
        }
        
        customer = CustomerCreate(**data)
        assert customer.birth_date == date(1990, 5, 15)
