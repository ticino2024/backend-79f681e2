"""API dependencies."""

from typing import List
from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import verify_token
from app.db.session import get_db
from app.db.models.user import User, UserRole
from app.repositories.user_repository import UserRepository


async def get_current_user_id(token_user_id: str = Depends(verify_token)) -> str:
    """
    Get current user ID from token.
    
    Args:
        token_user_id: User ID from JWT token
        
    Returns:
        User ID
    """
    return token_user_id


async def get_current_user(
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Get current user from database.
    
    Args:
        user_id: User ID from token
        db: Database session
        
    Returns:
        Current user
        
    Raises:
        HTTPException: If user not found
    """
    repository = UserRepository(db)
    user = await repository.get_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


def require_role(required_roles: List[UserRole]):
    """
    Dependency to require specific roles.
    
    Args:
        required_roles: List of required roles
        
    Returns:
        Dependency function
    """
    async def role_checker(current_user: User = Depends(get_current_user)) -> User:
        """
        Check if user has required role.
        
        Args:
            current_user: Current user
            
        Returns:
            Current user
            
        Raises:
            HTTPException: If user doesn't have required role
        """
        if current_user.role not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    
    return role_checker


# Specific role dependencies
async def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """Require admin role."""
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user
