"""User service for business logic."""

from typing import List, Optional
from datetime import datetime
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash, verify_password
from app.db.models.user import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    """Service for user business logic."""
    
    def __init__(self, session: AsyncSession):
        """Initialize service with database session."""
        self.repository = UserRepository(session)
    
    async def create_user(self, user_data: UserCreate) -> User:
        """
        Create a new user.
        
        Args:
            user_data: User creation data
            
        Returns:
            Created user
            
        Raises:
            HTTPException: If user already exists
        """
        # Check if user already exists
        existing_user = await self.repository.get_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
        
        # Hash password
        password_hash = get_password_hash(user_data.password)
        
        # Create user
        user_dict = user_data.model_dump(exclude={"password"})
        user_dict["password_hash"] = password_hash
        
        return await self.repository.create(user_dict)
    
    async def get_user_by_id(self, user_id: str) -> User:
        """
        Get user by ID.
        
        Args:
            user_id: User ID
            
        Returns:
            User
            
        Raises:
            HTTPException: If user not found
        """
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Get user by email.
        
        Args:
            email: User email
            
        Returns:
            User if found, None otherwise
        """
        return await self.repository.get_by_email(email)
    
    async def update_user(self, user_id: str, user_data: UserUpdate, requester_id: str, requester_role: UserRole) -> User:
        """
        Update user.
        
        Args:
            user_id: User ID to update
            user_data: Update data
            requester_id: ID of user making the request
            requester_role: Role of user making the request
            
        Returns:
            Updated user
            
        Raises:
            HTTPException: If user not found or unauthorized
        """
        # Check if user exists
        user = await self.get_user_by_id(user_id)
        
        # Check authorization
        if user_id != requester_id and requester_role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this user"
            )
        
        # If changing email, check for duplicates
        if user_data.email and user_data.email != user.email:
            existing_user = await self.repository.get_by_email(user_data.email)
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="User with this email already exists"
                )
        
        # Only admins can change roles
        if user_data.role and requester_role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to change user role"
            )
        
        # Update user
        update_dict = user_data.model_dump(exclude_unset=True)
        updated_user = await self.repository.update(user_id, update_dict)
        
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return updated_user
    
    async def delete_user(self, user_id: str, requester_role: UserRole) -> bool:
        """
        Delete user (soft delete).
        
        Args:
            user_id: User ID
            requester_role: Role of user making the request
            
        Returns:
            True if deleted
            
        Raises:
            HTTPException: If user not found or unauthorized
        """
        # Only admins can delete users
        if requester_role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete users"
            )
        
        deleted = await self.repository.delete(user_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return True
    
    async def list_users(self, skip: int = 0, limit: int = 100) -> tuple[List[User], int]:
        """
        List users with pagination.
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            Tuple of (users list, total count)
        """
        users = await self.repository.list_users(skip=skip, limit=limit)
        total = await self.repository.count_users()
        return users, total
    
    async def search_users(self, query: str, skip: int = 0, limit: int = 100) -> List[User]:
        """
        Search users by name or email.
        
        Args:
            query: Search query
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of matching users
        """
        return await self.repository.search_users(query=query, skip=skip, limit=limit)
    
    async def update_last_login(self, user_id: str) -> None:
        """
        Update user's last login timestamp.
        
        Args:
            user_id: User ID
        """
        await self.repository.update(user_id, {"last_login": datetime.utcnow()})
