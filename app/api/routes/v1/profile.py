"""User profile endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.db.models.user import User
from app.schemas.user import UserProfileResponse, UserProfileUpdate, UserResponse
from app.services.user_service import UserService

router = APIRouter()


@router.get(
    "",
    response_model=UserProfileResponse,
    summary="Get current user profile",
    description="Get the profile of the currently authenticated user",
    responses={
        200: {"description": "Profile retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user profile.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        User profile
    """
    return UserProfileResponse.model_validate(current_user)


@router.put(
    "",
    response_model=UserProfileResponse,
    summary="Update current user profile",
    description="Update the profile of the currently authenticated user",
    responses={
        200: {"description": "Profile updated successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def update_profile(
    profile_data: UserProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update current user profile.
    
    Args:
        profile_data: Profile update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated profile
    """
    service = UserService(db)
    
    # Convert profile update to user update (without role)
    from app.schemas.user import UserUpdate
    user_data = UserUpdate(name=profile_data.name)
    
    user = await service.update_user(
        user_id=current_user.id,
        user_data=user_data,
        requester_id=current_user.id,
        requester_role=current_user.role
    )
    return UserProfileResponse.model_validate(user)
