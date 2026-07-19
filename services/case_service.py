# services/case_service.py

from __future__ import annotations

from sqlalchemy.orm import Session

from models.case import Case
from repositories.case_repository import CaseRepository
from schemas.case import CaseCreate, CaseUpdate


class CaseService:
    """
    Coordinates business operations related to cases.
    """

    def __init__(self, session: Session) -> None:
        self._repository = CaseRepository(session)

    def create_case(self, data: CaseCreate) -> Case:
        existing = self._repository.get_by_case_number(data.case_number)
        if existing is not None:
            raise ValueError(
                f"Case '{data.case_number}' already exists."
            )

        case = Case(
            case_number=data.case_number,
            client_name=data.client_name,
            status=data.status,
        )

        return self._repository.create(case)

    def get_case(self, case_id: int) -> Case | None:
        return self._repository.get_by_id(case_id)

    def list_cases(self) -> list[Case]:
        return self._repository.list_all()

    def update_case(
        self,
        case_id: int,
        data: CaseUpdate,
    ) -> Case:
        case = self._repository.get_by_id(case_id)

        if case is None:
            raise ValueError("Case not found.")

        if data.client_name is not None:
            case.client_name = data.client_name

        if data.status is not None:
            case.status = data.status

        return self._repository.update(case)