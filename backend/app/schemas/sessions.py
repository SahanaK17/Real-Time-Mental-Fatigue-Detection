"""
Pydantic Schemas — Sessions
"""

from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from app.db.models import SessionStatus


class SessionCreate(BaseModel):
    hostname: str | None = Field(default=None, max_length=255)
    os_platform: str | None = Field(default=None, max_length=100)
    tracker_version: str | None = Field(default=None, max_length=20)


class SessionResponse(BaseModel):
    id: str
    user_id: str
    status: SessionStatus
    started_at: datetime
    ended_at: datetime | None = None
    duration_seconds: int | None = None
    hostname: str | None = None
    os_platform: str | None = None
    tracker_version: str | None = None
    total_keystrokes: int | None = None
    total_mouse_distance: float | None = None
    avg_fatigue_score: float | None = None
    max_fatigue_score: float | None = None

    model_config = {"from_attributes": True}

    @field_validator("id", "user_id", mode="before")
    @classmethod
    def serialize_uuid(cls, v) -> str:
        return str(v)


class SessionListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    sessions: list[SessionResponse]
