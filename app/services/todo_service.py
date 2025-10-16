"""Todo service for business logic."""

from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.todo import Todo, TodoStatus
from app.db.models.user import UserRole
from app.repositories.todo_repository import TodoRepository
from app.schemas.todo import TodoCreate, TodoUpdate


class TodoService:
    """Service for todo business logic."""
    
    def __init__(self, session: AsyncSession):
        """Initialize service with database session."""
        self.repository = TodoRepository(session)
    
    async def create_todo(self, todo_data: TodoCreate, user_id: str) -> Todo:
        """
        Create a new todo.
        
        Args:
            todo_data: Todo creation data
            user_id: Owner user ID
            
        Returns:
            Created todo
        """
        todo_dict = todo_data.model_dump()
        todo_dict["user_id"] = user_id
        
        # Set completed based on status
        if todo_dict["status"] == TodoStatus.COMPLETED:
            todo_dict["completed"] = True
        
        return await self.repository.create(todo_dict)
    
    async def get_todo_by_id(self, todo_id: str, user_id: str, user_role: UserRole) -> Todo:
        """
        Get todo by ID.
        
        Args:
            todo_id: Todo ID
            user_id: Requesting user ID
            user_role: Requesting user role
            
        Returns:
            Todo
            
        Raises:
            HTTPException: If todo not found or unauthorized
        """
        # Admins can see all todos
        if user_role == UserRole.ADMIN:
            todo = await self.repository.get_by_id(todo_id)
        else:
            # Regular users can only see their own todos
            todo = await self.repository.get_by_id(todo_id, user_id)
        
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        
        return todo
    
    async def update_todo(self, todo_id: str, todo_data: TodoUpdate, user_id: str) -> Todo:
        """
        Update todo.
        
        Args:
            todo_id: Todo ID
            todo_data: Update data
            user_id: Owner user ID
            
        Returns:
            Updated todo
            
        Raises:
            HTTPException: If todo not found
        """
        update_dict = todo_data.model_dump(exclude_unset=True)
        
        # Auto-set completed flag based on status
        if "status" in update_dict:
            if update_dict["status"] == TodoStatus.COMPLETED:
                update_dict["completed"] = True
            elif update_dict["status"] in [TodoStatus.PENDING, TodoStatus.IN_PROGRESS]:
                update_dict["completed"] = False
        
        # If completed flag is set manually
        if "completed" in update_dict:
            if update_dict["completed"] and "status" not in update_dict:
                update_dict["status"] = TodoStatus.COMPLETED
            elif not update_dict["completed"] and "status" not in update_dict:
                update_dict["status"] = TodoStatus.PENDING
        
        updated_todo = await self.repository.update(todo_id, user_id, update_dict)
        
        if not updated_todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        
        return updated_todo
    
    async def delete_todo(self, todo_id: str, user_id: str) -> bool:
        """
        Delete todo (soft delete).
        
        Args:
            todo_id: Todo ID
            user_id: Owner user ID
            
        Returns:
            True if deleted
            
        Raises:
            HTTPException: If todo not found
        """
        deleted = await self.repository.delete(todo_id, user_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        
        return True
    
    async def list_user_todos(
        self,
        user_id: str,
        status: Optional[TodoStatus] = None,
        skip: int = 0,
        limit: int = 100
    ) -> tuple[List[Todo], int]:
        """
        List user's todos with pagination.
        
        Args:
            user_id: User ID
            status: Optional status filter
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            Tuple of (todos list, total count)
        """
        todos = await self.repository.list_user_todos(
            user_id=user_id,
            status=status,
            skip=skip,
            limit=limit
        )
        total = await self.repository.count_user_todos(user_id=user_id, status=status)
        return todos, total
    
    async def list_all_todos(self, skip: int = 0, limit: int = 100) -> List[Todo]:
        """
        List all todos (admin only).
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of todos
        """
        return await self.repository.list_all_todos(skip=skip, limit=limit)
