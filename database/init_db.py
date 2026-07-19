# database/init_db.py

from __future__ import annotations

from database.base import Base
from database.session import engine


def initialize_database() -> None:
    """
    Create all database tables registered with SQLAlchemy metadata.
    """
    Base.metadata.create_all(bind=engine)