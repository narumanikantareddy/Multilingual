from datetime import datetime

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.app.database import get_db
from backend.app.models import AdmissionEvent


router = APIRouter(
    prefix="/admission-events",
    tags=["Admission Events"],
)


class AdmissionEventResponse(BaseModel):
    id: int
    college_id: int
    program_id: int
    event_type: str
    academic_year: str
    start_date: datetime | None
    end_date: datetime | None
    description: str | None
    source_document: str | None

    class Config:
        from_attributes = True


@router.get("", response_model=list[AdmissionEventResponse])
def get_admission_events(
    db: Session = Depends(get_db),
):
    events = db.scalars(
        select(AdmissionEvent)
        .order_by(AdmissionEvent.start_date)
    ).all()

    return events


@router.get("/{event_id}", response_model=AdmissionEventResponse)
def get_admission_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    event = db.scalar(
        select(AdmissionEvent)
        .where(AdmissionEvent.id == event_id)
    )

    if event is None:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404,
            detail="Admission event not found",
        )

    return event