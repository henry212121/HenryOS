# models/timeline.py

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class TimelineEvent(Base):
    """
    Represents a chronological event attached to a Case.

    Phone calls, transcripts, notes, emails and future event types
    are all stored as timeline events.
    """

    __tablename__ = "timeline_events"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    case_id: Mapped[int] = mapped_column(
        ForeignKey("cases.id", ondelete="CASCADE"),
        index=True,
    )

    event_type: Mapped[str] = mapped_column(
        String(50),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(255),
    )

    content: Mapped[str] = mapped_column(
        Text,
    )

    event_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    case: Mapped["Case"] = relationship(
        back_populates="timeline_events",
    )