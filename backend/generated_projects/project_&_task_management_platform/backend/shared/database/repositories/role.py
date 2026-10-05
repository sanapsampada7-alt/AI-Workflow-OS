from typing import List, Optional, Dict, Any
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.shared.database.models.role import Role

class RoleRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, description: Optional[str] = None) -> Role:
        role = Role(
            name=name,
            description=description
        )
        self.session.add(role)
        await self.session.commit()
        await self.session.refresh(role)
        return role

    async def get_by_id(self, role_id: int) -> Optional[Role]:
        stmt = select(Role).where(Role.id == role_id).options(selectinload(Role.users_link))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Optional[Role]:
        stmt = select(Role).where(Role.name == name)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Role]:
        stmt = select(Role).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, role_id: int, data: Dict[str, Any]) -> Optional[Role]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(Role).where(Role.id == role_id).values(**data).returning(Role)
        result = await self.session.execute(stmt)
        updated_role = result.scalar_one_or_none()
        if updated_role:
            await self.session.commit()
            await self.session.refresh(updated_role)
        return updated_role

    async def delete(self, role_id: int) -> bool:
        stmt = delete(Role).where(Role.id == role_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0