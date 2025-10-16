"""Todo repository for database operations."""

from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.todo import Todo, TodoStatus


class TodoRepository:
    """Repository for todo database operations."""
    
    def __init__(self, session: AsyncSession):
        """Initialize repository with database session."""
        self.session = session
    
    async def create(self, todo_data: dict) -> Todo:
        """
        Create a new todo.
        
        Args:
            todo_data: Todo data dictionary
            
        Returns:
            Created todo
        """
        todo = Todo(**todo_data)
        self.session.add(todo)
        await self.session.flush()
        await self.session.refresh(todo)
        return todo
    
    async def get_by_id(self, todo_id: str, user_id: Optional[str] = None) -> Optional[Todo]:
        """
        Get todo by ID.
        
        Args:
            todo_id: Todo ID
            user_id: Optional user ID to filter by ownership
            
        Returns:
            Todo if found, None otherwise
        """
        query = select(Todo).where(Todo.id == todo_id, Todo.is_active == True)
        
        if user_id:
            query = query.where(Todo.user_id == user_id)
        
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def update(self, todo_id: str, user_id: str, update_data: dict) -> Optional[Todo]:
        """
        Update todo.
        
        Args:
            todo_id: Todo ID
            user_id: User ID (for ownership check)
            update_data: Data to update
            
        Returns:
            Updated todo if found, None otherwise
        """
        await self.session.execute(
            update(Todo)
            .where(Todo.id == todo_id, Todo.user_id == user_id, Todo.is_active == True)
            .values(**update_data)
        )
        await self.session.flush()
        return await self.get_by_id(todo_id, user_id)
    
    async def delete(self, todo_id: str, user_id: str) -> bool:
        """
        Soft delete todo.
        
        Args:
            todo_id: Todo ID
            user_id: User ID (for ownership check)
            
        Returns:
            True if deleted, False otherwise
        """
        result = await self.session.execute(
            update(Todo)
            .where(Todo.id == todo_id, Todo.user_id == user_id, Todo.is_active == True)
            .values(is_active=False)
        )
        await self.session.flush()
        return result.rowcount > 0
    
    async def list_user_todos(
        self,
        user_id: str,
        status: Optional[TodoStatus] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Todo]:
        """
        List user's todos with pagination.
        
        Args:
            user_id: User ID
            status: Optional status filter
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of todos
        """
        query = select(Todo).where(
            Todo.user_id == user_id,
            Todo.is_active == True
        )
        
        if status:
            query = query.where(Todo.status == status)
        
        query = query.offset(skip).limit(limit).order_by(Todo.created_at.desc())
        
        result = await self.session.execute(query)
        return list(result.scalars().all())
    
    async def count_user_todos(self, user_id: str, status: Optional[TodoStatus] = None) -> int:
        """
        Count user's todos.
        
        Args:
            user_id: User ID
            status: Optional status filter
            
        Returns:
            Total number of todos
        """
        from sqlalchemy import func
        query = select(func.count(Todo.id)).where(
            Todo.user_id == user_id,
            Todo.is_active == True
        )
        
        if status:
            query = query.where(Todo.status == status)
        
        result = await self.session.execute(query)
        return result.scalar_one()
    
    async def list_all_todos(self, skip: int = 0, limit: int = 100) -> List[Todo]:
        """
        List all todos (admin only).
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of todos
        """
        result = await self.session.execute(
            select(Todo)
            .where(Todo.is_active == True)
            .offset(skip)
            .limit(limit)
            .order_by(Todo.created_at.desc())
        )
        return list(result.scalars().all())
