from typing import List, Optional, Dict, Any
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.task_service.app.models.task_status import TaskStatus

class TaskStatusRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, description: Optional[str] = None) -> TaskStatus:
        task_status = TaskStatus(
            name=name,
            description=description
        )
        self.session.add(task_status)
        await self.session.commit()
        await self.session.refresh(task_status)
        return task_status

    async def get_by_id(self, status_id: int) -> Optional[TaskStatus]:
        stmt = select(TaskStatus).where(TaskStatus.id == status_id).options(selectinload(TaskStatus.tasks))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Optional[TaskStatus]:
        stmt = select(TaskStatus).where(TaskStatus.name == name)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[TaskStatus]:
        stmt = select(TaskStatus).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, status_id: int, data: Dict[str, Any]) -> Optional[TaskStatus]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(TaskStatus).where(TaskStatus.id == status_id).values(**data).returning(TaskStatus)
        result = await self.session.execute(stmt)
        updated_status = result.scalar_one_or_none()
        if updated_status:
            await self.session.commit()
            await self.session.refresh(updated_status)
        return updated_status

    async def delete(self, status_id: int) -> bool:
        stmt = delete(TaskStatus).where(TaskStatus.id == status_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0