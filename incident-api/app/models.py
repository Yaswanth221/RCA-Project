from datetime import datetime
from dataclasses import dataclass
from .schemas import IncidentStatus


@dataclass
class Incident:
    incident_id: str
    service: str
    timestamp: datetime
    symptom: str
    status: IncidentStatus
    created_at: datetime