"""Todo Pydantic schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

from app.db.models.todo import TodoStatus


class TodoBase(BaseModel):
    """Base todo schema."""
    
    title: str = Field(..., min_length=1, max_length=200, description="Todo title")
    description: Optional[str] = Field(None, description="Todo description")


class TodoCreate(TodoBase):
    """Todo creation schema."""
    
    status: Optional[TodoStatus] = Field(default=TodoStatus.PENDING, description="Todo status")


class TodoUpdate(BaseModel):
    """Todo update schema."""
    
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Todo title")
    description: Optional[str] = Field(None, description="Todo description")
    status: Optional[TodoStatus] = Field(None, description="Todo status")
    completed: Optional[bool] = Field(None, description="Is todo completed")


class TodoResponse(TodoBase):
    """Todo response schema."""
    
    id: str = Field(..., description="Todo ID")
    status: TodoStatus = Field(..., description="Todo status")
    completed: bool = Field(..., description="Is todo completed")
    user_id: str = Field(..., description="User ID")
    is_active: bool = Field(..., description="Is todo active")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    model_config = {"from_attributes": True}
