from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.project_service.app.models.project_member import ProjectMember

class ProjectMemberRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, project_id: int, user_id: int, role: str) -> ProjectMember:
        project_member = ProjectMember(
            project_id=project_id,
            user_id=user_id,
            role=role
        )
        self.session.add(project_member)
        await self.session.commit()
        await self.session.refresh(project_member)
        return project_member

    async def get_by_ids(self, project_id: int, user_id: int) -> Optional[ProjectMember]:
        stmt = select(ProjectMember).where(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        ).options(
            selectinload(ProjectMember.project),
            selectinload(ProjectMember.user)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[ProjectMember]:
        stmt = select(ProjectMember).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_project_id(self, project_id: int, limit: int = 100, offset: int = 0) -> List[ProjectMember]:
        stmt = select(ProjectMember).where(ProjectMember.project_id == project_id).limit(limit).offset(offset).options(selectinload(ProjectMember.user))
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_id(self, user_id: int, limit: int = 100, offset: int = 0) -> List[ProjectMember]:
        stmt = select(ProjectMember).where(ProjectMember.user_id == user_id).limit(limit).offset(offset).options(selectinload(ProjectMember.project))
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, project_id: int, user_id: int, data: Dict[str, Any]) -> Optional[ProjectMember]:
        data.pop('project_id', None) # Prevent updating primary key components
        data.pop('user_id', None)

        stmt = update(ProjectMember).where(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        ).values(**data).returning(ProjectMember)
        result = await self.session.execute(stmt)
        updated_member = result.scalar_one_or_none()
        if updated_member:
            await self.session.commit()
            await self.session.refresh(updated_member)
        return updated_member

    async def delete(self, project_id: int, user_id: int) -> bool:
        stmt = delete(ProjectMember).where(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        )
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0