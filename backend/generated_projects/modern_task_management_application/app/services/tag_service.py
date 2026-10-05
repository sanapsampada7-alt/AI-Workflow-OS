from typing import List, Optional

from app.database.models import Tag
from app.repositories.tag_repository import TagRepository


class TagService:
    """Service layer for managing tag-related business logic."""

    def __init__(self, tag_repository: TagRepository):
        self.tag_repo = tag_repository

    def create_tag(self, name: str, user_id: int) -> Tag:
        """Creates a new tag for a given user."""
        # Business logic, e.g., tag name uniqueness for a user
        return self.tag_repo.create(name=name, user_id=user_id)

    def get_tag_by_id(self, tag_id: int) -> Optional[Tag]:
        """Retrieves a tag by its ID."""
        return self.tag_repo.get_by_id(tag_id)

    def get_all_tags_for_user(self, user_id: int, offset: int = 0, limit: int = 100) -> List[Tag]:
        """Retrieves all tags belonging to a specific user with pagination."""
        return self.tag_repo.get_all(user_id=user_id, offset=offset, limit=limit)

    def update_tag(self, tag_id: int, **kwargs) -> Optional[Tag]:
        """Updates an existing tag by its ID."""
        return self.tag_repo.update(tag_id, **kwargs)

    def delete_tag(self, tag_id: int) -> bool:
        """Deletes a tag by its ID."""
        return self.tag_repo.delete(tag_id)
