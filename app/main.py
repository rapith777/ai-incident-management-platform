
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models import Incident
from app.schemas import IncidentCreate, IncidentUpdate, IncidentResponse


app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Incident Management API is running"
    }


@app.post("/incidents", response_model=IncidentResponse)
def create_incident(incident: IncidentCreate, db: Session = Depends(get_db)):
    new_incident = Incident(
        service=incident.service,
        error_code=incident.error_code,
        message=incident.message,
        severity=incident.severity
    )

    db.add(new_incident)
    db.commit()
    db.refresh(new_incident)
    return new_incident


@app.get("/incidents", response_model=list[IncidentResponse])
def get_incidents(db: Session = Depends(get_db)):
    statement = select(Incident)
    result = db.scalars(statement)
    records = result.all()
    return records


@app.get("/incidents/{incident_id}", response_model=IncidentResponse)
def get_incident(incident_id: int, db: Session = Depends(get_db)):
    statement = select(Incident).where(Incident.id == incident_id)
    incident = db.scalar(statement)

    if incident is not None:
        return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )


@app.patch("/incidents/{incident_id}", response_model=IncidentResponse)
def update_incident(update: IncidentUpdate, incident_id: int, db: Session = Depends(get_db)):
    statement = select(Incident).where(Incident.id == incident_id)
    incident = db.scalar(statement)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    if update.severity is not None:
        incident.severity = update.severity

    db.commit()
    db.refresh(incident)

    return incident


@app.delete("/incidents/{incident_id}")
def delete_incident(incident_id: int, db: Session = Depends(get_db)):
    statement = select(Incident).where(Incident.id == incident_id)
    incident = db.scalar(statement)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    db.delete(incident)
    db.commit()

    return {"message": "Incident deleted successfully"}
