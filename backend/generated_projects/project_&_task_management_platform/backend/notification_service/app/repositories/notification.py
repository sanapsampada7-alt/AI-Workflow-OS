from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.notification_service.app.models.notification import Notification

class NotificationRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        recipient_id: int,
        type: str,
        message: str,
        is_read: bool = False,
        related_resource_type: Optional[str] = None,
        related_resource_id: Optional[int] = None
    ) -> Notification:
        notification = Notification(
            recipient_id=recipient_id,
            type=type,
            message=message,
            is_read=is_read,
            related_resource_type=related_resource_type,
            related_resource_id=related_resource_id
        )
        self.session.add(notification)
        await self.session.commit()
        await self.session.refresh(notification)
        return notification

    async def get_by_id(self, notification_id: int) -> Optional[Notification]:
        stmt = select(Notification).where(Notification.id == notification_id).options(selectinload(Notification.recipient))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Notification]:
        stmt = select(Notification).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_recipient_id(self, recipient_id: int, limit: int = 100, offset: int = 0, unread_only: bool = False) -> List[Notification]:
        stmt = select(Notification).where(Notification.recipient_id == recipient_id)
        if unread_only:
            stmt = stmt.where(Notification.is_read == False)
        stmt = stmt.limit(limit).offset(offset).order_by(Notification.created_at.desc())
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, notification_id: int, data: Dict[str, Any]) -> Optional[Notification]:
        data.pop('id', None) # Prevent updating primary key

        stmt = update(Notification).where(Notification.id == notification_id).values(**data).returning(Notification)
        result = await self.session.execute(stmt)
        updated_notification = result.scalar_one_or_none()
        if updated_notification:
            await self.session.commit()
            await self.session.refresh(updated_notification)
        return updated_notification

    async def delete(self, notification_id: int) -> bool:
        stmt = delete(Notification).where(Notification.id == notification_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0