import logging
from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from .schemas import IncidentCreateRequest, IncidentCreateResponse, IncidentStatus
from .models import Incident
from .store import incident_store

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="RCA Incident API",
    version="1.0.0",
    description="API to accept incidents into RCA system"
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "incident-api",
        "time": datetime.now(timezone.utc).isoformat()
    }


@app.post("/incidents", response_model=IncidentCreateResponse, status_code=201)
def create_incident(payload: IncidentCreateRequest):
    logger.info(
        "Received incident request: service=%s timestamp=%s symptom=%s",
        payload.service,
        payload.timestamp,
        payload.symptom
    )

    try:
        incident_id = str(uuid4())

        incident = Incident(
            incident_id=incident_id,
            service=payload.service,
            timestamp=payload.timestamp,
            symptom=payload.symptom,
            status=IncidentStatus.RECEIVED,
            created_at=datetime.now(timezone.utc)
        )

        incident_store[incident_id] = incident

        logger.info("Incident created successfully: incident_id=%s", incident_id)

        return IncidentCreateResponse(
            incident_id=incident_id,
            status=IncidentStatus.RECEIVED
        )

    except Exception:
        logger.exception("Unexpected error while creating incident")
        raise HTTPException(
            status_code=500,
            detail="Unable to create incident"
        )