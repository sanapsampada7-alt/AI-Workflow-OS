from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select, func

from app.database.models import Task, Project, Category, Tag
from app.repositories.base_repository import BaseRepository

class TaskRepository(BaseRepository):
    """Repository for managing Task data."""

    def __init__(self, session: Session):
        super().__init__(session, Task)

    def create(self, user_id: int, title: str, description: Optional[str] = None,
               due_date: Optional[datetime] = None, urgency: str = "medium",
               status: str = "pending", project_ids: Optional[List[int]] = None,
               category_ids: Optional[List[int]] = None, tag_ids: Optional[List[int]] = None) -> Task:
        """Creates a new task, associating it with projects, categories, and tags."""
        task = Task(
            user_id=user_id,
            title=title,
            description=description,
            due_date=due_date,
            urgency=urgency,
            status=status
        )
        self.session.add(task)
        self.session.flush() # Flush to assign ID before adding relationships

        if project_ids:
            projects = self.session.scalars(select(Project).where(Project.id.in_(project_ids))).all()
            task.projects.extend(projects)
        if category_ids:
            categories = self.session.scalars(select(Category).where(Category.id.in_(category_ids))).all()
            task.categories.extend(categories)
        if tag_ids:
            tags = self.session.scalars(select(Tag).where(Tag.id.in_(tag_ids))).all()
            task.tags.extend(tags)

        self.session.commit()
        self.session.refresh(task)
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieves a task by its ID, eagerly loading related user, projects, categories, and tags."""
        return super().get_by_id(task_id, load_relationships=["user", "projects", "categories", "tags"])

    def get_all(self, user_id: int, status: Optional[str] = None, urgency: Optional[str] = None,
                project_id: Optional[int] = None, category_id: Optional[int] = None,
                tag_id: Optional[int] = None, offset: int = 0, limit: int = 100) -> List[Task]:
        """Retrieves all tasks for a specific user, with optional filters and pagination.
        Related projects, categories, and tags are eagerly loaded.
        """
        stmt = select(self.model).where(self.model.user_id == user_id)

        if status:
            stmt = stmt.where(self.model.status == status)
        if urgency:
            stmt = stmt.where(self.model.urgency == urgency)
        if project_id:
            # Use .join() with the relationship to filter through the association table
            stmt = stmt.join(self.model.projects).where(Project.id == project_id)
        if category_id:
            stmt = stmt.join(self.model.categories).where(Category.id == category_id)
        if tag_id:
            stmt = stmt.join(self.model.tags).where(Tag.id == tag_id)

        # Eagerly load relationships to avoid N+1 queries
        stmt = stmt.options(
            selectinload(self.model.user),
            selectinload(self.model.projects),
            selectinload(self.model.categories),
            selectinload(self.model.tags)
        )

        stmt = stmt.offset(offset).limit(limit)
        return self.session.scalars(stmt).all()

    def update(self, task_id: int, project_ids: Optional[List[int]] = None,
               category_ids: Optional[List[int]] = None, tag_ids: Optional[List[int]] = None,
               **kwargs) -> Optional[Task]:
        """Updates an existing task, including its associations with projects, categories, and tags.
        If `_ids` lists are provided, they will replace existing associations.
        """
        # Load the task and its existing relationships
        task = self.get_by_id(task_id)

        if not task:
            return None

        # Update scalar attributes
        for key, value in kwargs.items():
            setattr(task, key, value)

        # Handle many-to-many relationships: clear existing and add new if provided
        if project_ids is not None: # If explicit list (even empty) is provided, replace
            task.projects.clear()
            if project_ids:
                projects = self.session.scalars(select(Project).where(Project.id.in_(project_ids))).all()
                task.projects.extend(projects)

        if category_ids is not None:
            task.categories.clear()
            if category_ids:
                categories = self.session.scalars(select(Category).where(Category.id.in_(category_ids))).all()
                task.categories.extend(categories)

        if tag_ids is not None:
            task.tags.clear()
            if tag_ids:
                tags = self.session.scalars(select(Tag).where(Tag.id.in_(tag_ids))).all()
                task.tags.extend(tags)

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    # `delete` is inherited from BaseRepository
