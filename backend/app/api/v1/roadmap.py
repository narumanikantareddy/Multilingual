
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import (
    AcademicRecord,
    AdmissionEvent,
    StudentDocument,
    StudentPreference,
)
from backend.app.services.recommendation_service import (
    get_recommendations,
)
from backend.app.services.roadmap_service import (
    build_admission_roadmap,
)
from backend.app.services.readiness_service import (
    calculate_admission_readiness,
)
from backend.app.services.document_service import (
    build_document_checklist,
)


router = APIRouter(
    prefix="/roadmap",
    tags=["Admission Roadmap"],
)


class RoadmapRequest(BaseModel):
    student_id: int
    qualification: str
    percentage: float
    subjects: str
    entrance_exam: str | None = None
    category: str = "General"

    preferred_branches: str | None = None
    preferred_states: str | None = None
    preferred_cities: str | None = None

    maximum_budget: float | None = None
    hostel_required: bool = False
    government_college_preferred: bool = False

    family_income: float | None = None


@router.post("")
def create_roadmap(
    request: RoadmapRequest,
    db: Session = Depends(get_db),
):
    # -------------------------------------------------
    # Build temporary academic record
    # -------------------------------------------------

    academic_record = AcademicRecord(
        qualification=request.qualification,
        percentage=request.percentage,
        subjects=request.subjects,
    )

    # -------------------------------------------------
    # Build temporary student preferences
    # -------------------------------------------------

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

    # -------------------------------------------------
    # Use the existing recommendation engine
    # -------------------------------------------------

    recommendations = get_recommendations(
        db=db,
        academic_record=academic_record,
        preference=preference,
        category=request.category,
        entrance_exam=request.entrance_exam,
        family_income=request.family_income,
    )

    # -------------------------------------------------
    # Extract scholarship information from the
    # existing recommendation results
    # -------------------------------------------------

    scholarships = []

    for recommendation in recommendations:
        recommendation_scholarships = recommendation.get(
            "scholarships",
            [],
        )

        scholarships.extend(recommendation_scholarships)

    # -------------------------------------------------
    # Get admission events for recommended programs
    # -------------------------------------------------

    program_ids = [
        recommendation["program_id"]
        for recommendation in recommendations
        if recommendation.get("program_id") is not None
    ]

    admission_events = []

    if program_ids:
        admission_events = db.scalars(
            select(AdmissionEvent)
            .where(
                AdmissionEvent.program_id.in_(program_ids)
            )
            .order_by(AdmissionEvent.start_date)
        ).all()

    # -------------------------------------------------
    # Build the admission roadmap
    # -------------------------------------------------

    roadmap = build_admission_roadmap(
        academic_record=academic_record,
        recommendations=recommendations,
        scholarships=scholarships,
        admission_events=admission_events,
    )

    # -------------------------------------------------
    # Build personalized document checklist
    # -------------------------------------------------

    student_documents = db.scalars(
       select(StudentDocument)
       .where(
           StudentDocument.student_id == request.student_id
        )
    ).all()

    documents = build_document_checklist(
        academic_record=academic_record,
        category=request.category,
        entrance_exam=request.entrance_exam,
        family_income=request.family_income,
        student_documents=student_documents,
)

    # -------------------------------------------------
    # Calculate admission readiness score
    # -------------------------------------------------

    readiness = calculate_admission_readiness(
        academic_record=academic_record,
        recommendations=recommendations,
        scholarships=scholarships,
        admission_events=admission_events,
        documents=documents,
    )

    # -------------------------------------------------
    # Add readiness information to roadmap response
    # -------------------------------------------------

    roadmap["readiness"] = readiness

    # -------------------------------------------------
    # Add document checklist to roadmap response
    # -------------------------------------------------

    roadmap["documents"] = documents

    return roadmap