"""Health check endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.db.session import get_db

router = APIRouter()


@router.get(
    "/health",
    summary="Health check",
    description="Check if the API is running",
    response_description="Health status"
)
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status
    """
    return {
        "status": "healthy",
        "message": "API is running"
    }


@router.get(
    "/health/db",
    summary="Database health check",
    description="Check if the database connection is working",
    response_description="Database health status"
)
async def database_health_check(db: AsyncSession = Depends(get_db)):
    """
    Database health check endpoint.
    
    Args:
        db: Database session
        
    Returns:
        Database health status
    """
    try:
        # Try to execute a simple query
        result = await db.execute(text("SELECT 1"))
        result.scalar()
        
        return {
            "status": "healthy",
            "message": "Database connection is working"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "message": f"Database connection failed: {str(e)}"
        }
