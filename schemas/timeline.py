# schemas/timeline.py

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class TimelineEventBase(BaseModel):
    event_type: str
    title: str
    content: str


class TimelineEventCreate(TimelineEventBase):
    case_id: int


class TimelineEventRead(TimelineEventBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    case_id: int
    event_time: datetime
    created_at: datetime