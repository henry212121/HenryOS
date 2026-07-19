# models/case.py

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Case(Base):
    """
    Root aggregate for a client case.

    Every activity in HenryOS is associated with a Case.
    """

    __tablename__ = "cases"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    case_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
    )

    client_name: Mapped[str] = mapped_column(
        String(255),
        index=True,
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="Open",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    timeline_events: Mapped[list["TimelineEvent"]] = relationship(
        back_populates="case",
        cascade="all, delete-orphan",
        order_by="TimelineEvent.event_time",
    )