from pydantic import BaseModel, field_validator
from datetime import datetime
import re


class ShortenRequest(BaseModel):
    url: str

    @field_validator("url")
    @classmethod
    def must_be_valid_url(cls, v):
        v = v.strip()
        if not re.match(r"^https?://", v):
            raise ValueError("URL must start with http:// or https://")
        if len(v) > 2048:
            raise ValueError("URL too long")
        return v


class ShortenResponse(BaseModel):
    short_url: str
    short_code: str


class StatsResponse(BaseModel):
    original_url: str
    short_code: str
    total_clicks: int
    created_at: datetime
