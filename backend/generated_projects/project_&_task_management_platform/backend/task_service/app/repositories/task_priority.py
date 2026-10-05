from typing import List, Optional, Dict, Any
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.task_service.app.models.task_priority import TaskPriority

class TaskPriorityRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, description: Optional[str] = None) -> TaskPriority:
        task_priority = TaskPriority(
            name=name,
            description=description
        )
        self.session.add(task_priority)
        await self.session.commit()
        await self.session.refresh(task_priority)
        return task_priority

    async def get_by_id(self, priority_id: int) -> Optional[TaskPriority]:
        stmt = select(TaskPriority).where(TaskPriority.id == priority_id).options(selectinload(TaskPriority.tasks))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Optional[TaskPriority]:
        stmt = select(TaskPriority).where(TaskPriority.name == name)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[TaskPriority]:
        stmt = select(TaskPriority).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, priority_id: int, data: Dict[str, Any]) -> Optional[TaskPriority]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(TaskPriority).where(TaskPriority.id == priority_id).values(**data).returning(TaskPriority)
        result = await self.session.execute(stmt)
        updated_priority = result.scalar_one_or_none()
        if updated_priority:
            await self.session.commit()
            await self.session.refresh(updated_priority)
        return updated_priority

    async def delete(self, priority_id: int) -> bool:
        stmt = delete(TaskPriority).where(TaskPriority.id == priority_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0