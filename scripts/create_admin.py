"""Script to create an admin user."""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.core.security import get_password_hash
from app.db.models.user import User, UserRole


async def create_admin_user():
    """Create an admin user."""
    async with AsyncSessionLocal() as session:
        try:
            # Check if admin already exists
            from sqlalchemy import select
            result = await session.execute(
                select(User).where(User.email == "admin@example.com")
            )
            existing_admin = result.scalar_one_or_none()
            
            if existing_admin:
                print("Admin user already exists!")
                return
            
            # Create admin user
            admin = User(
                email="admin@example.com",
                name="Admin User",
                password_hash=get_password_hash("AdminPass123!"),
                role=UserRole.ADMIN,
                email_verified=True,
                is_active=True
            )
            
            session.add(admin)
            await session.commit()
            await session.refresh(admin)
            
            print("✅ Admin user created successfully!")
            print(f"Email: admin@example.com")
            print(f"Password: AdminPass123!")
            print(f"Role: {admin.role}")
            print(f"\n⚠️  Please change the password after first login!")
            
        except Exception as e:
            print(f"❌ Error creating admin user: {e}")
            await session.rollback()


if __name__ == "__main__":
    print("Creating admin user...")
    asyncio.run(create_admin_user())
