# repositories/case_repository.py

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.case import Case
from repositories.base_repository import BaseRepository


class CaseRepository(BaseRepository[Case]):
    """
    Persistence operations for Case entities.
    """

    def __init__(self, session: Session) -> None:
        super().__init__(session)

    def create(self, case: Case) -> Case:
        return self.add(case)

    def get_by_id(self, case_id: int) -> Case | None:
        return self.session.get(Case, case_id)

    def get_by_case_number(self, case_number: str) -> Case | None:
        statement = select(Case).where(Case.case_number == case_number)
        return self.session.scalar(statement)

    def list_all(self) -> list[Case]:
        statement = select(Case).order_by(Case.created_at.desc())
        return list(self.session.scalars(statement))

    def update(self, case: Case) -> Case:
        self.commit()
        self.refresh(case)
        return case