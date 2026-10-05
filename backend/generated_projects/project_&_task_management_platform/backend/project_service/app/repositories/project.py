from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.project_service.app.models.project import Project

class ProjectRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, owner_id: int, status: str = "active", description: Optional[str] = None) -> Project:
        project = Project(
            name=name,
            description=description,
            owner_id=owner_id,
            status=status
        )
        self.session.add(project)
        await self.session.commit()
        await self.session.refresh(project)
        return project

    async def get_by_id(self, project_id: int) -> Optional[Project]:
        stmt = select(Project).where(Project.id == project_id).options(
            selectinload(Project.owner),
            selectinload(Project.members),
            selectinload(Project.tasks)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Project]:
        stmt = select(Project).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_owner_id(self, owner_id: int, limit: int = 100, offset: int = 0) -> List[Project]:
        stmt = select(Project).where(Project.owner_id == owner_id).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, project_id: int, data: Dict[str, Any]) -> Optional[Project]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(Project).where(Project.id == project_id).values(**data).returning(Project)
        result = await self.session.execute(stmt)
        updated_project = result.scalar_one_or_none()
        if updated_project:
            await self.session.commit()
            await self.session.refresh(updated_project)
        return updated_project

    async def delete(self, project_id: int) -> bool:
        stmt = delete(Project).where(Project.id == project_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0