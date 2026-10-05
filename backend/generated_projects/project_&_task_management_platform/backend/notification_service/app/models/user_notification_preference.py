from typing import Optional
from sqlalchemy import Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.shared.database.models.base import Base

class UserNotificationPreference(Base):
    __tablename__ = "user_notification_preferences"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True, nullable=False)
    email_enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    in_app_enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    task_assigned_email: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    task_assigned_in_app: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    project_update_email: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    project_update_in_app: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    deadline_alert_email: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    deadline_alert_in_app: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="notification_preferences")