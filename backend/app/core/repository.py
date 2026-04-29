from datetime import datetime, timezone
from typing import Generic, TypeVar

from sqlmodel import Session, SQLModel, select

T = TypeVar("T", bound=SQLModel)


class BaseRepository(Generic[T]):
    def __init__(self, session: Session, model: type[T]) -> None:
        self.session = session
        self.model = model

    def get_by_id(self, entity_id: int) -> T | None:
        return self.session.get(self.model, entity_id)

    def list_all(self, skip: int = 0, limit: int = 100) -> list[T]:
        statement = select(self.model).offset(skip).limit(limit)
        return list(self.session.exec(statement))

    def count(self) -> int:
        statement = select(self.model)
        return len(list(self.session.exec(statement)))

    def create(self, entity: T) -> T:
        self.session.add(entity)
        self.session.flush()
        self.session.refresh(entity)
        return entity

    def update(self, entity: T) -> T:
        self.session.add(entity)
        self.session.flush()
        self.session.refresh(entity)
        return entity

    def soft_delete(self, entity: T) -> None:
        if hasattr(entity, "deleted_at"):
            setattr(entity, "deleted_at", datetime.now(timezone.utc))
            self.session.add(entity)
            self.session.flush()
            return
        self.hard_delete(entity)

    def hard_delete(self, entity: T) -> None:
        self.session.delete(entity)
        self.session.flush()
