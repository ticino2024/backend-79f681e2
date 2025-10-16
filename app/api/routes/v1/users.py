"""User management endpoints."""

from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_admin
from app.db.session import get_db
from app.db.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.schemas.common import PaginatedResponse, PaginationParams
from app.services.user_service import UserService

router = APIRouter()


@router.get(
    "",
    response_model=PaginatedResponse[UserResponse],
    summary="List users",
    description="Get a paginated list of all users (admin only)",
    responses={
        200: {"description": "Users retrieved successfully"},
        403: {"description": "Insufficient permissions"}
    }
)
async def list_users(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    """
    List all users with pagination (admin only).
    
    Args:
        page: Page number
        size: Page size
        current_user: Current authenticated admin user
        db: Database session
        
    Returns:
        Paginated list of users
    """
    service = UserService(db)
    skip = (page - 1) * size
    users, total = await service.list_users(skip=skip, limit=size)
    
    return PaginatedResponse.create(
        data=[UserResponse.model_validate(user) for user in users],
        total=total,
        page=page,
        size=size
    )


@router.get(
    "/search",
    response_model=list[UserResponse],
    summary="Search users",
    description="Search users by name or email (admin only)",
    responses={
        200: {"description": "Search results"},
        403: {"description": "Insufficient permissions"}
    }
)
async def search_users(
    q: str = Query(..., min_length=1, description="Search query"),
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    """
    Search users by name or email (admin only).
    
    Args:
        q: Search query
        current_user: Current authenticated admin user
        db: Database session
        
    Returns:
        List of matching users
    """
    service = UserService(db)
    users = await service.search_users(query=q)
    return [UserResponse.model_validate(user) for user in users]


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID",
    description="Get a specific user by ID",
    responses={
        200: {"description": "User retrieved successfully"},
        404: {"description": "User not found"}
    }
)
async def get_user(
    user_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get user by ID.
    
    Args:
        user_id: User ID
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        User details
    """
    service = UserService(db)
    user = await service.get_user_by_id(user_id)
    return UserResponse.model_validate(user)


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user",
    description="Update user information",
    responses={
        200: {"description": "User updated successfully"},
        403: {"description": "Insufficient permissions"},
        404: {"description": "User not found"}
    }
)
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update user information.
    
    Args:
        user_id: User ID to update
        user_data: Update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated user
    """
    service = UserService(db)
    user = await service.update_user(
        user_id=user_id,
        user_data=user_data,
        requester_id=current_user.id,
        requester_role=current_user.role
    )
    return UserResponse.model_validate(user)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user",
    description="Delete a user (soft delete, admin only)",
    responses={
        204: {"description": "User deleted successfully"},
        403: {"description": "Insufficient permissions"},
        404: {"description": "User not found"}
    }
)
async def delete_user(
    user_id: str,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    """
    Delete user (soft delete, admin only).
    
    Args:
        user_id: User ID
        current_user: Current authenticated admin user
        db: Database session
    """
    service = UserService(db)
    await service.delete_user(user_id=user_id, requester_role=current_user.role)
