# config/settings.py

from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(
        default="HenryOS v0.2",
    )

    app_version: str = Field(
        default="0.2.0",
    )

    environment: str = Field(
        default="development",
    )

    database_url: str = Field(
        default="sqlite:///henryos.db",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()