# schemas/case.py

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CaseBase(BaseModel):
    case_number: str
    client_name: str
    status: str = "Open"


class CaseCreate(CaseBase):
    pass


class CaseUpdate(BaseModel):
    client_name: str | None = None
    status: str | None = None


class CaseRead(CaseBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime