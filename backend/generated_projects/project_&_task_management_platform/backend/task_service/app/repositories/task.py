from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.task_service.app.models.task import Task

class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        title: str,
        project_id: int,
        status_id: int,
        priority_id: int,
        description: Optional[str] = None,
        assigned_to_id: Optional[int] = None,
        due_date: Optional[datetime] = None
    ) -> Task:
        task = Task(
            title=title,
            description=description,
            project_id=project_id,
            assigned_to_id=assigned_to_id,
            status_id=status_id,
            priority_id=priority_id,
            due_date=due_date
        )
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def get_by_id(self, task_id: int) -> Optional[Task]:
        stmt = select(Task).where(Task.id == task_id).options(
            selectinload(Task.project),
            selectinload(Task.assignee),
            selectinload(Task.status),
            selectinload(Task.priority)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Task]:
        stmt = select(Task).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_project_id(self, project_id: int, limit: int = 100, offset: int = 0) -> List[Task]:
        stmt = select(Task).where(Task.project_id == project_id).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_assignee_id(self, assignee_id: int, limit: int = 100, offset: int = 0) -> List[Task]:
        stmt = select(Task).where(Task.assigned_to_id == assignee_id).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, task_id: int, data: Dict[str, Any]) -> Optional[Task]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(Task).where(Task.id == task_id).values(**data).returning(Task)
        result = await self.session.execute(stmt)
        updated_task = result.scalar_one_or_none()
        if updated_task:
            await self.session.commit()
            await self.session.refresh(updated_task)
        return updated_task

    async def delete(self, task_id: int) -> bool:
        stmt = delete(Task).where(Task.id == task_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0