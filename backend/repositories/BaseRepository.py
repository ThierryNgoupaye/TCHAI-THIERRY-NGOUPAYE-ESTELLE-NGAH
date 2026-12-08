from typing import TypeVar, Generic

from sqlalchemy import select, func
from sqlalchemy.orm import Session, scoped_session

T = TypeVar("T")
ID = TypeVar("ID")


class BaseRepository(Generic[T, ID]):

    def __init__(self, model: type[T], session: scoped_session[Session]):
        self._model = model
        self._session = session

    def find_by_id(self, entity_id: ID) -> T | None:
        return self._session.get(self._model, entity_id)

    def find_all(self) -> list[T]:
        stmt = select(self._model)
        return list(self._session.scalars(stmt).all())

    def save(self, entity: T) -> T:
        self._session.add(entity)
        return entity

    def save_all(self, entities: list[T]) -> list[T]:
        self._session.add_all(entities)
        return entities

    def delete(self, entity: T) -> None:
        self._session.delete(entity)

    def delete_by_id(self, entity_id: ID) -> bool:
        entity = self.find_by_id(entity_id)

        if entity is None:
            return False

        self.delete(entity)
        return True

    def exists_by_id(self, entity_id: ID) -> bool:
        return self.find_by_id(entity_id) is not None

    def count(self) -> int:
        stmt = select(func.count()).select_from(self._model)
        return self._session.execute(stmt).scalar_one()