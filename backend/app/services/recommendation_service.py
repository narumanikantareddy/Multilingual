


from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.app.models import (
    AcademicRecord,
    College,
    Fee,
    Program,
    StudentPreference,
)
from backend.app.services.eligibility_service import check_eligibility
from backend.app.services.scholarship_service import (
    get_matching_scholarships,
)


def _contains_preference(
    preference_value: str | None,
    actual_value: str | None,
) -> bool:
    """
    Check whether an actual value exists in a
    comma-separated preference list.
    """

    if not preference_value or not actual_value:
        return False

    preferred_values = {
        value.strip().lower()
        for value in preference_value.split(",")
        if value.strip()
    }

    return actual_value.strip().lower() in preferred_values


def calculate_match_score(
    program: Program,
    college: College,
    preference: StudentPreference | None,
    fee_amount: float | None,
):
    """
    Calculate an explainable recommendation score.

    Maximum score = 100.
    """

    score = 0
    reasons = []

    # ---------------------------------------------
    # 1. Branch preference — 25 points
    # ---------------------------------------------

    if preference and _contains_preference(
        preference.preferred_branches,
        program.branch,
    ):
        score += 25
        reasons.append(
            "Preferred branch matched."
        )

    # ---------------------------------------------
    # 2. State preference — 20 points
    # ---------------------------------------------

    college_state = (
        college.state.name
        if college.state
        else None
    )

    if preference and _contains_preference(
        preference.preferred_states,
        college_state,
    ):
        score += 20
        reasons.append(
            "Preferred state matched."
        )

    # ---------------------------------------------
    # 3. City preference — 10 points
    # ---------------------------------------------

    if preference and _contains_preference(
        preference.preferred_cities,
        college.city,
    ):
        score += 10
        reasons.append(
            "Preferred city matched."
        )

    # ---------------------------------------------
    # 4. Budget — 20 points
    # ---------------------------------------------

    if preference and preference.maximum_budget is not None:

        if fee_amount is not None:

            if fee_amount <= preference.maximum_budget:
                score += 20
                reasons.append(
                    "Program is within the preferred budget."
                )
            else:
                reasons.append(
                    "Program exceeds the preferred budget."
                )

        else:
            reasons.append(
                "Fee information is unavailable."
            )

    # ---------------------------------------------
    # 5. Hostel — 10 points
    # ---------------------------------------------

    if preference and preference.hostel_required:

        if college.hostel_available:
            score += 10
            reasons.append(
                "Required hostel facility is available."
            )
        else:
            reasons.append(
                "Required hostel facility is unavailable."
            )

    else:
        # No hostel requirement.
        score += 10

    # ---------------------------------------------
    # 6. Government college — 15 points
    # ---------------------------------------------

    if preference and preference.government_college_preferred:

        ownership = (
            college.ownership or ""
        ).lower()

        if (
            "government" in ownership
            or "govt" in ownership
        ):
            score += 15
            reasons.append(
                "Government college preference matched."
            )
        else:
            reasons.append(
                "Government college preference not matched."
            )

    else:
        # Student has no government-college preference.
        score += 15

    return {
        "match_score": score,
        "reasons": reasons,
    }


def get_recommendations(
    db: Session,
    academic_record: AcademicRecord,
    preference: StudentPreference | None = None,
    category: str = "General",
    entrance_exam: str | None = None,
    family_income: float | None = None,
):
    """
    Find eligible programs, calculate recommendation scores,
    and attach matching scholarships.
    """

    programs = db.scalars(
        select(Program)
        .options(
            joinedload(Program.college)
            .joinedload(College.state)
        )
    ).unique().all()

    recommendations = []

    for program in programs:

        # -----------------------------------------
        # 1. Check eligibility
        # -----------------------------------------

        eligibility = check_eligibility(
            db=db,
            academic_record=academic_record,
            program=program,
            category=category,
            entrance_exam=entrance_exam,
        )

        # Only recommend eligible programs.
        if not eligibility["eligible"]:
            continue

        college = program.college

        # -----------------------------------------
        # 2. Find current/lowest fee
        # -----------------------------------------

        fee_amount = db.scalar(
            select(Fee.amount)
            .where(
                Fee.program_id == program.id,
                Fee.college_id == college.id,
            )
            .order_by(Fee.id)
        )

        # -----------------------------------------
        # 3. Calculate recommendation score
        # -----------------------------------------

        match = calculate_match_score(
            program=program,
            college=college,
            preference=preference,
            fee_amount=fee_amount,
        )

        # -----------------------------------------
        # 4. Find matching scholarships
        # -----------------------------------------

        scholarships = get_matching_scholarships(
            db=db,
            percentage=academic_record.percentage,
            category=category,
            program=program.degree.strip(),
            family_income=family_income,
        )

        # -----------------------------------------
        # 5. Build recommendation
        # -----------------------------------------

        recommendations.append(
            {
                "college_id": college.id,
                "college_name": college.name,

                "program_id": program.id,
                "program_name": program.name,

                "branch": program.branch,
                "degree": program.degree,

                "state": (
                    college.state.name
                    if college.state
                    else None
                ),

                "city": college.city,

                "fee": fee_amount,

                "match_score": match["match_score"],

                "reasons": match["reasons"],

                "eligibility": eligibility,

                "scholarships": scholarships,
            }
        )

    # ---------------------------------------------
    # 6. Highest score first
    # ---------------------------------------------

    recommendations.sort(
        key=lambda item: item["match_score"],
        reverse=True,
    )

    return recommendations