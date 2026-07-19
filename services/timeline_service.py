# services/timeline_service.py

from __future__ import annotations

from sqlalchemy.orm import Session

from models.timeline import TimelineEvent
from repositories.case_repository import CaseRepository
from repositories.timeline_repository import TimelineRepository
from schemas.timeline import TimelineEventCreate


class TimelineService:
    """
    Coordinates timeline event operations.
    """

    def __init__(self, session: Session) -> None:
        self._case_repository = CaseRepository(session)
        self._timeline_repository = TimelineRepository(session)

    def add_event(
        self,
        data: TimelineEventCreate,
    ) -> TimelineEvent:
        case = self._case_repository.get_by_id(data.case_id)

        if case is None:
            raise ValueError("Case not found.")

        event = TimelineEvent(
            case_id=data.case_id,
            event_type=data.event_type,
            title=data.title,
            content=data.content,
        )

        return self._timeline_repository.create(event)

    def list_case_events(
        self,
        case_id: int,
    ) -> list[TimelineEvent]:
        return self._timeline_repository.list_for_case(case_id)

    def get_event(
        self,
        event_id: int,
    ) -> TimelineEvent | None:
        return self._timeline_repository.get_by_id(event_id)