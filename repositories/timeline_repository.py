# repositories/timeline_repository.py

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.timeline import TimelineEvent
from repositories.base_repository import BaseRepository


class TimelineRepository(BaseRepository[TimelineEvent]):
    """
    Persistence operations for TimelineEvent entities.
    """

    def __init__(self, session: Session) -> None:
        super().__init__(session)

    def create(self, event: TimelineEvent) -> TimelineEvent:
        return self.add(event)

    def get_by_id(self, event_id: int) -> TimelineEvent | None:
        return self.session.get(TimelineEvent, event_id)

    def list_for_case(self, case_id: int) -> list[TimelineEvent]:
        statement = (
            select(TimelineEvent)
            .where(TimelineEvent.case_id == case_id)
            .order_by(TimelineEvent.event_time.asc())
        )
        return list(self.session.scalars(statement))

    def update(self, event: TimelineEvent) -> TimelineEvent:
        self.commit()
        self.refresh(event)
        return event