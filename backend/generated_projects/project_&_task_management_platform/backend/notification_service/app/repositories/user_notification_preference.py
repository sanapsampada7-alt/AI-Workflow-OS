from typing import List, Optional, Dict, Any
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from backend.notification_service.app.models.user_notification_preference import UserNotificationPreference

class UserNotificationPreferenceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        user_id: int,
        email_enabled: bool = True,
        in_app_enabled: bool = True,
        task_assigned_email: bool = True,
        task_assigned_in_app: bool = True,
        project_update_email: bool = True,
        project_update_in_app: bool = True,
        deadline_alert_email: bool = True,
        deadline_alert_in_app: bool = True
    ) -> UserNotificationPreference:
        preferences = UserNotificationPreference(
            user_id=user_id,
            email_enabled=email_enabled,
            in_app_enabled=in_app_enabled,
            task_assigned_email=task_assigned_email,
            task_assigned_in_app=task_assigned_in_app,
            project_update_email=project_update_email,
            project_update_in_app=project_update_in_app,
            deadline_alert_email=deadline_alert_email,
            deadline_alert_in_app=deadline_alert_in_app
        )
        self.session.add(preferences)
        await self.session.commit()
        await self.session.refresh(preferences)
        return preferences

    async def get_by_id(self, preference_id: int) -> Optional[UserNotificationPreference]:
        stmt = select(UserNotificationPreference).where(UserNotificationPreference.id == preference_id).options(selectinload(UserNotificationPreference.user))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_user_id(self, user_id: int) -> Optional[UserNotificationPreference]:
        stmt = select(UserNotificationPreference).where(UserNotificationPreference.user_id == user_id).options(selectinload(UserNotificationPreference.user))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[UserNotificationPreference]:
        stmt = select(UserNotificationPreference).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, preference_id: int, data: Dict[str, Any]) -> Optional[UserNotificationPreference]:
        data.pop('id', None) # Prevent updating primary key
        data.pop('user_id', None) # Prevent updating foreign key to user

        stmt = update(UserNotificationPreference).where(UserNotificationPreference.id == preference_id).values(**data).returning(UserNotificationPreference)
        result = await self.session.execute(stmt)
        updated_preferences = result.scalar_one_or_none()
        if updated_preferences:
            await self.session.commit()
            await self.session.refresh(updated_preferences)
        return updated_preferences

    async def delete(self, preference_id: int) -> bool:
        stmt = delete(UserNotificationPreference).where(UserNotificationPreference.id == preference_id)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0