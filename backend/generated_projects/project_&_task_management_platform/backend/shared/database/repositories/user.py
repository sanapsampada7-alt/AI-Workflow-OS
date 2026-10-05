from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.shared.database.models.user import User

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, username: str, email: str, hashed_password: str) -> User:
        user = User(
            username=username,
            email=email,
            hashed_password=hashed_password
        )
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def get_by_id(self, user_id: int) -> Optional[User]:
        stmt = select(User).where(User.id == user_id).options(
            selectinload(User.roles_link),
            selectinload(User.owned_projects),
            selectinload(User.project_memberships),
            selectinload(User.assigned_tasks),
            selectinload(User.notifications),
            selectinload(User.notification_preferences)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        stmt = select(User).where(User.email == email)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_username(self, username: str) -> Optional[User]:
        stmt = select(User).where(User.username == username)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[User]:
        stmt = select(User).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, user_id: int, data: Dict[str, Any]) -> Optional[User]:
        # Ensure updated_at is handled by the model's default/onupdate
        data.pop('id', None) # Prevent updating primary key

        stmt = update(User).where(User.id == user_id).values(**data).returning(User)
        result = await self.session.execute(stmt)
        updated_user = result.scalar_one_or_none()
        if updated_user:
            await self.session.commit()
            await self.session.refresh(updated_user)
        return updated_user

    async def delete(self, user_id: int) -> bool:
        stmt = delete(User).where(User.id == user_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0