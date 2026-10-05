from typing import List, Optional, Dict, Any
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.shared.database.models.user_role import UserRole

class UserRoleRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_id: int, role_id: int) -> UserRole:
        user_role = UserRole(
            user_id=user_id,
            role_id=role_id
        )
        self.session.add(user_role)
        await self.session.commit()
        await self.session.refresh(user_role)
        return user_role

    async def get_by_ids(self, user_id: int, role_id: int) -> Optional[UserRole]:
        stmt = select(UserRole).where(UserRole.user_id == user_id, UserRole.role_id == role_id).options(
            selectinload(UserRole.user),
            selectinload(UserRole.role)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[UserRole]:
        stmt = select(UserRole).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_id(self, user_id: int, limit: int = 100, offset: int = 0) -> List[UserRole]:
        stmt = select(UserRole).where(UserRole.user_id == user_id).limit(limit).offset(offset).options(selectinload(UserRole.role))
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_role_id(self, role_id: int, limit: int = 100, offset: int = 0) -> List[UserRole]:
        stmt = select(UserRole).where(UserRole.role_id == role_id).limit(limit).offset(offset).options(selectinload(UserRole.user))
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def delete(self, user_id: int, role_id: int) -> bool:
        stmt = delete(UserRole).where(UserRole.user_id == user_id, UserRole.role_id == role_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0