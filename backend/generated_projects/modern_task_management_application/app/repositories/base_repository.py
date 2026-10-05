from typing import List, Optional, TypeVar, Type
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select, func
from sqlalchemy.ext.declarative import DeclarativeMeta

# Define a type variable for our SQLAlchemy models
# This helps with type hinting in the BaseRepository
SQLAlchemyModel = TypeVar('SQLAlchemyModel', bound=DeclarativeMeta)

class BaseRepository:
    """Base repository class providing common CRUD operations."""

    def __init__(self, session: Session, model: Type[SQLAlchemyModel]):
        self.session = session
        self.model = model

    def create(self, **kwargs) -> SQLAlchemyModel:
        """Creates a new record in the database."""
        obj = self.model(**kwargs)
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def get_by_id(self, obj_id: int, load_relationships: Optional[List[str]] = None) -> Optional[SQLAlchemyModel]:
        """Retrieves a record by its ID, optionally loading relationships."""
        stmt = select(self.model).where(self.model.id == obj_id)
        if load_relationships:
            for rel in load_relationships:
                stmt = stmt.options(selectinload(getattr(self.model, rel)))
        result = self.session.scalars(stmt).first()
        return result

    def get_all(self,
                offset: int = 0,
                limit: int = 100,
                load_relationships: Optional[List[str]] = None) -> List[SQLAlchemyModel]:
        """Retrieves all records with pagination, optionally loading relationships."""
        stmt = select(self.model).offset(offset).limit(limit)
        if load_relationships:
            for rel in load_relationships:
                stmt = stmt.options(selectinload(getattr(self.model, rel)))
        result = self.session.scalars(stmt).all()
        return result

    def update(self, obj_id: int, **kwargs) -> Optional[SQLAlchemyModel]:
        """Updates an existing record by its ID."""
        obj = self.get_by_id(obj_id)
        if not obj:
            return None
        for key, value in kwargs.items():
            setattr(obj, key, value)
        self.session.add(obj) # Re-add to ensure session tracks changes if object was detached
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def delete(self, obj_id: int) -> bool:
        """Deletes a record by its ID."""
        obj = self.get_by_id(obj_id)
        if obj:
            self.session.delete(obj)
            self.session.commit()
            return True
        return False
