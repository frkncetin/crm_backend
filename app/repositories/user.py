"""
User repository for authentication and user management
"""
from typing import Dict, Optional, List
from datetime import datetime

from app.models.user import User, UserRole
from app.core.security import hash_password, verify_password


class UserRepository:
    """Repository for user data management"""
    
    def __init__(self):
        self.users: Dict[str, User] = {}
        self.next_id = 1
        self._initialize_fake_data()
    
    def _initialize_fake_data(self):
        """Initialize with some fake users for testing"""
        # Admin user
        admin = User(
            id="1",
            username="admin",
            email="admin@crm.com",
            password_hash=hash_password("admin123"),
            role=UserRole.CRM_ADMIN,
            is_active=True,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.users[admin.id] = admin
        
        # Customer user linked to individual customer (id: 1)
        customer1 = User(
            id="2",
            username="ahmet.yilmaz",
            email="ahmet.yilmaz@example.com",
            password_hash=hash_password("customer123"),
            role=UserRole.CUSTOMER,
            is_active=True,
            customer_id="1",
            customer_type="individual",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.users[customer1.id] = customer1
        
        # Customer user linked to corporate customer (id: 1)
        customer2 = User(
            id="3",
            username="abc.teknoloji",
            email="info@abcteknoloji.com",
            password_hash=hash_password("customer123"),
            role=UserRole.CUSTOMER,
            is_active=True,
            customer_id="1",
            customer_type="corporate",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.users[customer2.id] = customer2
        
        self.next_id = 4
    
    def create(self, user: User) -> User:
        """Create a new user"""
        user.id = str(self.next_id)
        user.created_at = datetime.now()
        user.updated_at = datetime.now()
        self.users[user.id] = user
        self.next_id += 1
        return user
    
    def get_all(self) -> List[User]:
        """Get all users"""
        return list(self.users.values())
    
    def get_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return self.users.get(user_id)
    
    def get_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        for user in self.users.values():
            if user.username == username:
                return user
        return None
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        for user in self.users.values():
            if user.email == email:
                return user
        return None
    
    def get_by_customer_id(self, customer_id: str, customer_type: str) -> Optional[User]:
        """Get user by customer ID and type"""
        for user in self.users.values():
            if user.customer_id == customer_id and user.customer_type == customer_type:
                return user
        return None
    
    def update(self, user_id: str, user_data: dict) -> Optional[User]:
        """Update user"""
        user = self.users.get(user_id)
        if not user:
            return None
        
        # Update allowed fields
        for key, value in user_data.items():
            if hasattr(user, key) and key not in ['id', 'created_at']:
                setattr(user, key, value)
        
        user.updated_at = datetime.now()
        return user
    
    def delete(self, user_id: str) -> bool:
        """Delete user"""
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False
    
    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """
        Authenticate user with username and password
        
        Args:
            username: Username
            password: Plain text password
            
        Returns:
            User if authentication successful, None otherwise
        """
        user = self.get_by_username(username)
        if not user:
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        if not user.is_active:
            return None
        
        # Update last login
        user.last_login = datetime.now()
        return user


# Singleton instance
user_repository = UserRepository()
