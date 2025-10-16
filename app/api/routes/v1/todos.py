"""Todo endpoints."""

from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_admin
from app.db.session import get_db
from app.db.models.user import User
from app.db.models.todo import TodoStatus
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.schemas.common import PaginatedResponse
from app.services.todo_service import TodoService

router = APIRouter()


@router.post(
    "",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new todo",
    description="Create a new todo item for the current user",
    responses={
        201: {"description": "Todo created successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def create_todo(
    todo_data: TodoCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new todo.
    
    Args:
        todo_data: Todo creation data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Created todo
    """
    service = TodoService(db)
    todo = await service.create_todo(todo_data=todo_data, user_id=current_user.id)
    return TodoResponse.model_validate(todo)


@router.get(
    "",
    response_model=PaginatedResponse[TodoResponse],
    summary="List user's todos",
    description="Get a paginated list of todos for the current user",
    responses={
        200: {"description": "Todos retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def list_todos(
    status: Optional[TodoStatus] = Query(None, description="Filter by status"),
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    List current user's todos with pagination.
    
    Args:
        status: Optional status filter
        page: Page number
        size: Page size
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Paginated list of todos
    """
    service = TodoService(db)
    skip = (page - 1) * size
    todos, total = await service.list_user_todos(
        user_id=current_user.id,
        status=status,
        skip=skip,
        limit=size
    )
    
    return PaginatedResponse.create(
        data=[TodoResponse.model_validate(todo) for todo in todos],
        total=total,
        page=page,
        size=size
    )


@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Get todo by ID",
    description="Get a specific todo by ID",
    responses={
        200: {"description": "Todo retrieved successfully"},
        404: {"description": "Todo not found"},
        401: {"description": "Not authenticated"}
    }
)
async def get_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get todo by ID.
    
    Args:
        todo_id: Todo ID
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Todo details
    """
    service = TodoService(db)
    todo = await service.get_todo_by_id(
        todo_id=todo_id,
        user_id=current_user.id,
        user_role=current_user.role
    )
    return TodoResponse.model_validate(todo)


@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Update todo",
    description="Update a todo item",
    responses={
        200: {"description": "Todo updated successfully"},
        404: {"description": "Todo not found"},
        401: {"description": "Not authenticated"}
    }
)
async def update_todo(
    todo_id: str,
    todo_data: TodoUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update todo.
    
    Args:
        todo_id: Todo ID
        todo_data: Update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated todo
    """
    service = TodoService(db)
    todo = await service.update_todo(
        todo_id=todo_id,
        todo_data=todo_data,
        user_id=current_user.id
    )
    return TodoResponse.model_validate(todo)


@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete todo",
    description="Delete a todo item (soft delete)",
    responses={
        204: {"description": "Todo deleted successfully"},
        404: {"description": "Todo not found"},
        401: {"description": "Not authenticated"}
    }
)
async def delete_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Delete todo (soft delete).
    
    Args:
        todo_id: Todo ID
        current_user: Current authenticated user
        db: Database session
    """
    service = TodoService(db)
    await service.delete_todo(todo_id=todo_id, user_id=current_user.id)
