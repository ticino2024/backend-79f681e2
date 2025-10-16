"""Todo database model."""

from enum import Enum as PyEnum
from sqlalchemy import Column, String, Boolean, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship

from app.db.base import BaseModel


class TodoStatus(str, PyEnum):
    """Todo status enumeration."""
    
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Todo(BaseModel):
    """Todo model."""
    
    __tablename__ = "todos"
    
    title = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(Enum(TodoStatus), nullable=False, default=TodoStatus.PENDING)
    completed = Column(Boolean, default=False, nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="todos")
    
    def __repr__(self):
        return f"<Todo(id={self.id}, title={self.title}, status={self.status})>"
