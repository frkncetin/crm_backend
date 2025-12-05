"""Unit Tests for Customer Repository"""
import pytest
from datetime import date
from app.models.customer import IndividualCustomer
from app.repositories.customer import CustomerRepository


@pytest.fixture
def repository():
    """Create a fresh repository instance for each test"""
    repo = CustomerRepository()
    # Clear existing data
    repo._customers.clear()
    repo._next_id = 1
    return repo


@pytest.fixture
def sample_customer():
    """Create a sample customer for testing"""
    return IndividualCustomer(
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


class TestCustomerRepository:
    """Test cases for CustomerRepository"""
    
    def test_create_customer(self, repository, sample_customer):
        """Test creating a new customer"""
        created = repository.create(sample_customer)
        
        assert created.id == 1
        assert created.first_name == "Test"
        assert created.email == "test@example.com"
        assert repository.count() == 1
    
    def test_create_multiple_customers(self, repository):
        """Test creating multiple customers increments IDs"""
        customer1 = IndividualCustomer(
            id=None,
            first_name="First",
            last_name="Customer",
            email="first@example.com",
            password="hashed_pass1",
            nat_id="11111111111",
            father_name="Father1",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        customer2 = IndividualCustomer(
            id=None,
            first_name="Second",
            last_name="Customer",
            email="second@example.com",
            password="hashed_pass2",
            nat_id="22222222222",
            father_name="Father2",
            birth_date=date(1991, 2, 2),
            account_manager_id=1
        )
        
        created1 = repository.create(customer1)
        created2 = repository.create(customer2)
        
        assert created1.id == 1
        assert created2.id == 2
        assert repository.count() == 2
    
    def test_get_all_customers(self, repository, sample_customer):
        """Test retrieving all customers"""
        repository.create(sample_customer)
        
        customers = repository.get_all()
        
        assert len(customers) == 1
        assert customers[0].email == "test@example.com"
    
    def test_get_all_customers_empty(self, repository):
        """Test retrieving all customers when repository is empty"""
        customers = repository.get_all()
        
        assert len(customers) == 0
        assert isinstance(customers, list)
    
    def test_get_by_id_existing(self, repository, sample_customer):
        """Test retrieving customer by ID when it exists"""
        created = repository.create(sample_customer)
        
        found = repository.get_by_id(created.id)
        
        assert found is not None
        assert found.id == created.id
        assert found.email == "test@example.com"
    
    def test_get_by_id_non_existing(self, repository):
        """Test retrieving customer by ID when it doesn't exist"""
        found = repository.get_by_id(9999)
        
        assert found is None
    
    def test_get_by_email_existing(self, repository, sample_customer):
        """Test retrieving customer by email when it exists"""
        repository.create(sample_customer)
        
        found = repository.get_by_email("test@example.com")
        
        assert found is not None
        assert found.email == "test@example.com"
        assert found.first_name == "Test"
    
    def test_get_by_email_non_existing(self, repository):
        """Test retrieving customer by email when it doesn't exist"""
        found = repository.get_by_email("nonexistent@example.com")
        
        assert found is None
    
    def test_get_by_nat_id_existing(self, repository, sample_customer):
        """Test retrieving customer by nat_id when it exists"""
        repository.create(sample_customer)
        
        found = repository.get_by_nat_id("12345678901")
        
        assert found is not None
        assert found.nat_id == "12345678901"
        assert found.first_name == "Test"
    
    def test_get_by_nat_id_non_existing(self, repository):
        """Test retrieving customer by nat_id when it doesn't exist"""
        found = repository.get_by_nat_id("99999999999")
        
        assert found is None
    
    def test_update_customer_existing(self, repository, sample_customer):
        """Test updating an existing customer"""
        created = repository.create(sample_customer)
        
        updated_customer = IndividualCustomer(
            id=created.id,
            first_name="Updated",
            last_name="Name",
            email="updated@example.com",
            password="new_hashed_password",
            nat_id="99999999999",
            father_name="New Father",
            birth_date=date(1995, 5, 5),
            account_manager_id=2
        )
        
        result = repository.update(created.id, updated_customer)
        
        assert result is not None
        assert result.first_name == "Updated"
        assert result.email == "updated@example.com"
        assert result.nat_id == "99999999999"
    
    def test_update_customer_non_existing(self, repository):
        """Test updating a non-existing customer"""
        updated_customer = IndividualCustomer(
            id=9999,
            first_name="Updated",
            last_name="Name",
            email="updated@example.com",
            password="new_hashed_password",
            nat_id="99999999999",
            father_name="New Father",
            birth_date=date(1995, 5, 5),
            account_manager_id=2
        )
        
        result = repository.update(9999, updated_customer)
        
        assert result is None
    
    def test_delete_customer_existing(self, repository, sample_customer):
        """Test deleting an existing customer"""
        created = repository.create(sample_customer)
        assert repository.count() == 1
        
        result = repository.delete(created.id)
        
        assert result is True
        assert repository.count() == 0
        assert repository.get_by_id(created.id) is None
    
    def test_delete_customer_non_existing(self, repository):
        """Test deleting a non-existing customer"""
        result = repository.delete(9999)
        
        assert result is False
    
    def test_count_empty(self, repository):
        """Test count when repository is empty"""
        assert repository.count() == 0
    
    def test_count_with_customers(self, repository):
        """Test count with multiple customers"""
        for i in range(5):
            customer = IndividualCustomer(
                id=None,
                first_name=f"Customer{i}",
                last_name=f"Last{i}",
                email=f"customer{i}@example.com",
                password="hashed_password",
                nat_id=f"1111111111{i}",
                father_name="Father",
                birth_date=date(1990, 1, 1),
                account_manager_id=1
            )
            repository.create(customer)
        
        assert repository.count() == 5
    
    def test_initialize_fake_data(self):
        """Test that fake data is initialized on repository creation"""
        repo = CustomerRepository()
        
        assert repo.count() == 5
        
        # Check first customer
        customer = repo.get_by_id(1)
        assert customer is not None
        assert customer.first_name == "Ahmet"
        assert customer.email == "ahmet.yilmaz@example.com"
    
    def test_email_uniqueness_check(self, repository):
        """Test checking for duplicate emails"""
        customer1 = IndividualCustomer(
            id=None,
            first_name="First",
            last_name="Customer",
            email="same@example.com",
            password="hashed_password",
            nat_id="11111111111",
            father_name="Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        repository.create(customer1)
        
        # Check if email already exists
        existing = repository.get_by_email("same@example.com")
        assert existing is not None
        
        # Check different email
        not_existing = repository.get_by_email("different@example.com")
        assert not_existing is None
    
    def test_nat_id_uniqueness_check(self, repository):
        """Test checking for duplicate nat_ids"""
        customer1 = IndividualCustomer(
            id=None,
            first_name="First",
            last_name="Customer",
            email="first@example.com",
            password="hashed_password",
            nat_id="12345678901",
            father_name="Father",
            birth_date=date(1990, 1, 1),
            account_manager_id=1
        )
        
        repository.create(customer1)
        
        # Check if nat_id already exists
        existing = repository.get_by_nat_id("12345678901")
        assert existing is not None
        
        # Check different nat_id
        not_existing = repository.get_by_nat_id("99999999999")
        assert not_existing is None
