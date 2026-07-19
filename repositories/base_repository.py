# repositories/base_repository.py

from __future__ import annotations

from typing import Generic, TypeVar

from sqlalchemy.orm import Session

ModelT = TypeVar("ModelT")


class BaseRepository(Generic[ModelT]):
    """
    Base repository providing common persistence operations.
    """

    def __init__(self, session: Session) -> None:
        self._session = session

    @property
    def session(self) -> Session:
        return self._session

    def add(self, entity: ModelT) -> ModelT:
        self._session.add(entity)
        self._session.commit()
        self._session.refresh(entity)
        return entity

    def delete(self, entity: ModelT) -> None:
        self._session.delete(entity)
        self._session.commit()

    def commit(self) -> None:
        self._session.commit()

    def refresh(self, entity: ModelT) -> None:
        self._session.refresh(entity)