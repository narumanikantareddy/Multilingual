from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.services.scholarship_service import (
    get_matching_scholarships,
)


router = APIRouter(
    prefix="/scholarships",
    tags=["Scholarships"],
)


class ScholarshipRequest(BaseModel):
    percentage: float
    category: str = "General"
    program: str
    family_income: float | None = None


@router.post("/match")
def match_scholarships(
    request: ScholarshipRequest,
    db: Session = Depends(get_db),
):
    scholarships = get_matching_scholarships(
        db=db,
        percentage=request.percentage,
        category=request.category,
        program=request.program,
        family_income=request.family_income,
    )

    return {
        "count": len(scholarships),
        "scholarships": scholarships,
    }