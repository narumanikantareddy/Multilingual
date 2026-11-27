from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.database import SessionLocal
from backend.app.models import AcademicRecord, Program
from backend.app.services.eligibility_service import check_eligibility


router = APIRouter(
    prefix="/eligibility",
    tags=["Eligibility"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


class EligibilityRequest(BaseModel):
    program_id: int
    qualification: str
    percentage: float
    subjects: str
    entrance_exam: str | None = None
    category: str = "General"


@router.post("/check")
def eligibility_check(
    request: EligibilityRequest,
    db: Session = Depends(get_db),
):
    # Find the requested program
    program = db.get(Program, request.program_id)

    if not program:
        raise HTTPException(
            status_code=404,
            detail="Program not found",
        )

    # Create an academic record for evaluation
    academic_record = AcademicRecord(
        qualification=request.qualification,
        percentage=request.percentage,
        subjects=request.subjects,
    )

    # Run eligibility engine
    result = check_eligibility(
        db=db,
        academic_record=academic_record,
        program=program,
        category=request.category,
        entrance_exam=request.entrance_exam,
    )

    return result