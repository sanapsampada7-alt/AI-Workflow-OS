from typing import List, Optional

from app.database.models import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:
    """Service layer for managing category-related business logic."""

    def __init__(self, category_repository: CategoryRepository):
        self.category_repo = category_repository

    def create_category(self, name: str, user_id: int) -> Category:
        """Creates a new category for a given user."""
        # Business logic, e.g., category name uniqueness for a user
        return self.category_repo.create(name=name, user_id=user_id)

    def get_category_by_id(self, category_id: int) -> Optional[Category]:
        """Retrieves a category by its ID."""
        return self.category_repo.get_by_id(category_id)

    def get_all_categories_for_user(
        self, user_id: int, offset: int = 0, limit: int = 100
    ) -> List[Category]:
        """Retrieves all categories belonging to a specific user with pagination."""
        return self.category_repo.get_all(user_id=user_id, offset=offset, limit=limit)

    def update_category(self, category_id: int, **kwargs) -> Optional[Category]:
        """Updates an existing category by its ID."""
        return self.category_repo.update(category_id, **kwargs)

    def delete_category(self, category_id: int) -> bool:
        """Deletes a category by its ID."""
        return self.category_repo.delete(category_id)
