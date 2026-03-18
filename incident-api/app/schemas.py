from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class IncidentStatus(str, Enum):
    RECEIVED = "RECEIVED"
    ANALYZING = "ANALYZING"
    RESOLVED = "RESOLVED"
    FAILED = "FAILED"


class IncidentCreateRequest(BaseModel):
    service: str = Field(..., min_length=2, max_length=100, description="Affected service name")
    timestamp: datetime = Field(..., description="Incident observed time in ISO format")
    symptom: str = Field(..., min_length=3, max_length=500, description="Short description of issue")


class IncidentCreateResponse(BaseModel):
    incident_id: str
    status: IncidentStatus