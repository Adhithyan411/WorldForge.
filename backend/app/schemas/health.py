"""Health check response schema."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Schema returned by the GET /health endpoint."""

    status: Literal["ok"]
    service: str
    version: str
    environment: str
    timestamp: datetime
