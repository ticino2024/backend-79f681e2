"""User repository for database operations."""

from typing import List, Optional
from sqlalchemy import select, update, delete, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.user import User, UserRole


class UserRepository:
    """Repository for user database operations."""
    
    def __init__(self, session: AsyncSession):
        """Initialize repository with database session."""
        self.session = session
    
    async def create(self, user_data: dict) -> User:
        """
        Create a new user.
        
        Args:
            user_data: User data dictionary
            
        Returns:
            Created user
        """
        user = User(**user_data)
        self.session.add(user)
        await self.session.flush()
        await self.session.refresh(user)
        return user
    
    async def get_by_id(self, user_id: str) -> Optional[User]:
        """
        Get user by ID.
        
        Args:
            user_id: User ID
            
        Returns:
            User if found, None otherwise
        """
        result = await self.session.execute(
            select(User).where(User.id == user_id, User.is_active == True)
        )
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """
        Get user by email.
        
        Args:
            email: User email
            
        Returns:
            User if found, None otherwise
        """
        result = await self.session.execute(
            select(User).where(User.email == email, User.is_active == True)
        )
        return result.scalar_one_or_none()
    
    async def update(self, user_id: str, update_data: dict) -> Optional[User]:
        """
        Update user.
        
        Args:
            user_id: User ID
            update_data: Data to update
            
        Returns:
            Updated user if found, None otherwise
        """
        await self.session.execute(
            update(User)
            .where(User.id == user_id, User.is_active == True)
            .values(**update_data)
        )
        await self.session.flush()
        return await self.get_by_id(user_id)
    
    async def delete(self, user_id: str) -> bool:
        """
        Soft delete user.
        
        Args:
            user_id: User ID
            
        Returns:
            True if deleted, False otherwise
        """
        result = await self.session.execute(
            update(User)
            .where(User.id == user_id, User.is_active == True)
            .values(is_active=False)
        )
        await self.session.flush()
        return result.rowcount > 0
    
    async def list_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """
        List users with pagination.
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of users
        """
        result = await self.session.execute(
            select(User)
            .where(User.is_active == True)
            .offset(skip)
            .limit(limit)
            .order_by(User.created_at.desc())
        )
        return list(result.scalars().all())
    
    async def count_users(self) -> int:
        """
        Count total active users.
        
        Returns:
            Total number of active users
        """
        from sqlalchemy import func
        result = await self.session.execute(
            select(func.count(User.id)).where(User.is_active == True)
        )
        return result.scalar_one()
    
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
        search_pattern = f"%{query}%"
        result = await self.session.execute(
            select(User)
            .where(
                User.is_active == True,
                or_(
                    User.name.ilike(search_pattern),
                    User.email.ilike(search_pattern)
                )
            )
            .offset(skip)
            .limit(limit)
            .order_by(User.created_at.desc())
        )
        return list(result.scalars().all())
