"""
Authentication service for user login, registration and token management
"""
from typing import Optional
from datetime import timedelta

from app.models.user import User, UserRole
from app.schemas.auth import LoginRequest, RegisterRequest, LoginResponse, TokenData, UserResponse
from app.repositories.user import user_repository
from app.core.security import create_access_token, verify_token, hash_password, ACCESS_TOKEN_EXPIRE_MINUTES


class AuthService:
    """Service for authentication operations"""
    
    def __init__(self):
        self.user_repo = user_repository
    
    def login(self, login_data: LoginRequest) -> Optional[LoginResponse]:
        """
        Authenticate user and return access token
        
        Args:
            login_data: Login credentials (username, password)
            
        Returns:
            LoginResponse with access token and user info, or None if authentication fails
        """
        # Authenticate user
        user = self.user_repo.authenticate_user(login_data.username, login_data.password)
        if not user:
            return None
        
        # Create access token
        token_data = {
            "user_id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role.value
        }
        
        access_token = create_access_token(
            data=token_data,
            expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        )
        
        # Convert user to response schema (exclude password)
        user_response = UserResponse(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
            is_active=user.is_active,
            customer_id=user.customer_id,
            customer_type=user.customer_type,
            created_at=user.created_at,
            updated_at=user.updated_at,
            last_login=user.last_login
        )
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user=user_response
        )
    
    def register(self, register_data: RegisterRequest) -> Optional[User]:
        """
        Register a new user
        
        Args:
            register_data: Registration data
            
        Returns:
            Created user, or None if username/email already exists
        """
        # Check if username already exists
        if self.user_repo.get_by_username(register_data.username):
            return None
        
        # Check if email already exists
        if self.user_repo.get_by_email(register_data.email):
            return None
        
        # Create new user
        new_user = User(
            username=register_data.username,
            email=register_data.email,
            password_hash=hash_password(register_data.password),
            role=register_data.role,
            is_active=True,
            customer_id=register_data.customer_id,
            customer_type=register_data.customer_type
        )
        
        return self.user_repo.create(new_user)
    
    def get_user_from_token(self, token: str) -> Optional[User]:
        """
        Get user from JWT token
        
        Args:
            token: JWT access token
            
        Returns:
            User if token is valid, None otherwise
        """
        # Verify and decode token
        payload = verify_token(token)
        if not payload:
            return None
        
        # Get user ID from payload
        user_id = payload.get("user_id")
        if not user_id:
            return None
        
        # Get user from repository
        user = self.user_repo.get_by_id(user_id)
        if not user or not user.is_active:
            return None
        
        return user
    
    def get_current_user_response(self, user: User) -> UserResponse:
        """
        Convert User model to UserResponse (without password)
        
        Args:
            user: User model
            
        Returns:
            UserResponse schema
        """
        return UserResponse(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
            is_active=user.is_active,
            customer_id=user.customer_id,
            customer_type=user.customer_type,
            created_at=user.created_at,
            updated_at=user.updated_at,
            last_login=user.last_login
        )


# Singleton instance
auth_service = AuthService()
