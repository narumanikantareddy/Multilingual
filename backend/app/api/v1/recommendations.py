from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import AcademicRecord, StudentPreference
from backend.app.services.recommendation_service import (
    get_recommendations,
)


router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"],
)


class RecommendationRequest(BaseModel):
    qualification: str
    percentage: float
    subjects: str
    entrance_exam: str | None = None
    category: str = "General"
    family_income: float | None = None
    preferred_branches: str | None = None
    preferred_states: str | None = None
    preferred_cities: str | None = None
    maximum_budget: float | None = None
    hostel_required: bool = False
    government_college_preferred: bool = False


@router.post("")
def recommend(
    request: RecommendationRequest,
    db: Session = Depends(get_db),
):
    academic_record = AcademicRecord(
        qualification=request.qualification,
        percentage=request.percentage,
        subjects=request.subjects,
    )

    preference = StudentPreference(
        preferred_branches=request.preferred_branches,
        preferred_states=request.preferred_states,
        preferred_cities=request.preferred_cities,
        maximum_budget=request.maximum_budget,
        hostel_required=request.hostel_required,
        government_college_preferred=(
            request.government_college_preferred
        ),
    )

    recommendations = get_recommendations(
        db=db,
        academic_record=academic_record,
        preference=preference,
        category=request.category,
        entrance_exam=request.entrance_exam,
        family_income=request.family_income,
    )

    return {
        "count": len(recommendations),
        "recommendations": recommendations,
    }