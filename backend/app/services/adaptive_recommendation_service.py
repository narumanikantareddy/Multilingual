# from __future__ import annotations

# from typing import Any


# def _contains_preference(
#     preference_value: str | None,
#     actual_value: str | None,
# ) -> bool:
#     """
#     Check whether an actual value exists in a comma-separated
#     student preference list.
#     """

#     if not preference_value or not actual_value:
#         return False

#     preferred_values = {
#         value.strip().lower()
#         for value in preference_value.split(",")
#         if value.strip()
#     }

#     return actual_value.strip().lower() in preferred_values


# def normalize_budget_score(
#     fee_amount: float | None,
#     maximum_budget: float | None,
# ) -> float:
#     """
#     Calculate a normalized budget compatibility score
#     between 0 and 1.

#     A value of 1 means the fee is comfortably within
#     the student's budget.
#     """

#     if maximum_budget is None:
#         return 0.5

#     if fee_amount is None:
#         return 0.0

#     if maximum_budget <= 0:
#         return 0.0

#     if fee_amount <= maximum_budget:
#         return 1.0

#     # Gradually reduce the score when the fee exceeds
#     # the preferred budget.
#     difference_ratio = (
#         fee_amount - maximum_budget
#     ) / maximum_budget

#     return max(0.0, 1.0 - difference_ratio)


# def calculate_adaptive_weights(
#     preference,
# ) -> dict[str, float]:
#     """
#     Calculate adaptive criterion weights based on the
#     information provided by the student.

#     Only preferences that are explicitly provided receive
#     higher importance. The final weights are normalized
#     so that their total equals 1.
#     """

#     raw_weights = {
#         "branch": 1.0,
#         "state": 1.0,
#         "city": 0.5,
#         "budget": 1.0,
#         "hostel": 0.5,
#         "government": 0.5,
#     }

#     if preference is None:
#         total = sum(raw_weights.values())

#         return {
#             key: value / total
#             for key, value in raw_weights.items()
#         }

#     # Increase importance when the student explicitly
#     # provides a preference for that criterion.

#     if preference.preferred_branches:
#         raw_weights["branch"] = 3.0

#     if preference.preferred_states:
#         raw_weights["state"] = 2.5

#     if preference.preferred_cities:
#         raw_weights["city"] = 2.0

#     if preference.maximum_budget is not None:
#         raw_weights["budget"] = 3.0

#     if preference.hostel_required:
#         raw_weights["hostel"] = 2.0

#     if preference.government_college_preferred:
#         raw_weights["government"] = 2.0

#     total = sum(raw_weights.values())

#     return {
#         key: value / total
#         for key, value in raw_weights.items()
#     }


# def calculate_criterion_scores(
#     program,
#     college,
#     preference,
#     fee_amount: float | None,
# ) -> dict[str, float]:
#     """
#     Calculate normalized compatibility scores for each
#     recommendation criterion.

#     Every score is between 0 and 1.
#     """

#     if preference is None:
#         return {
#             "branch": 0.5,
#             "state": 0.5,
#             "city": 0.5,
#             "budget": 0.5,
#             "hostel": 0.5,
#             "government": 0.5,
#         }

#     branch_score = (
#         1.0
#         if _contains_preference(
#             preference.preferred_branches,
#             program.branch,
#         )
#         else 0.0
#     )

#     state_name = (
#         college.state.name
#         if getattr(college, "state", None)
#         else None
#     )

#     state_score = (
#         1.0
#         if _contains_preference(
#             preference.preferred_states,
#             state_name,
#         )
#         else 0.0
#     )

#     city_score = (
#         1.0
#         if _contains_preference(
#             preference.preferred_cities,
#             college.city,
#         )
#         else 0.0
#     )

#     budget_score = normalize_budget_score(
#         fee_amount=fee_amount,
#         maximum_budget=preference.maximum_budget,
#     )

#     if preference.hostel_required:
#         hostel_score = (
#             1.0
#             if college.hostel_available
#             else 0.0
#         )
#     else:
#         hostel_score = 1.0

#     ownership = (
#         college.ownership or ""
#     ).lower()

#     is_government = (
#         "government" in ownership
#         or "govt" in ownership
#     )

#     if preference.government_college_preferred:
#         government_score = (
#             1.0 if is_government else 0.0
#         )
#     else:
#         government_score = 1.0

#     return {
#         "branch": branch_score,
#         "state": state_score,
#         "city": city_score,
#         "budget": budget_score,
#         "hostel": hostel_score,
#         "government": government_score,
#     }


# def calculate_adaptive_match_score(
#     program,
#     college,
#     preference,
#     fee_amount: float | None,
# ) -> dict[str, Any]:
#     """
#     Proposed adaptive multi-criteria recommendation method.

#     The final score is calculated using:

#         Final Score =
#         sum(criterion compatibility × adaptive criterion weight)

#     The score is returned on a 0-100 scale.
#     """

#     weights = calculate_adaptive_weights(
#         preference
#     )

#     criterion_scores = calculate_criterion_scores(
#         program=program,
#         college=college,
#         preference=preference,
#         fee_amount=fee_amount,
#     )

#     weighted_score = sum(
#         weights[criterion]
#         * criterion_scores[criterion]
#         for criterion in weights
#     )

#     final_score = round(
#         weighted_score * 100,
#         2,
#     )

#     return {
#         "adaptive_score": final_score,
#         "weights": weights,
#         "criterion_scores": criterion_scores,
#     }

#     from sqlalchemy import select
# from sqlalchemy.orm import Session, joinedload

# from backend.app.models import (
#     AcademicRecord,
#     College,
#     Fee,
#     Program,
#     StudentPreference,
# )
# from backend.app.services.eligibility_service import (
#     check_eligibility,
# )


# def get_adaptive_recommendations(
#     db: Session,
#     academic_record: AcademicRecord,
#     preference: StudentPreference | None = None,
#     category: str = "General",
#     entrance_exam: str | None = None,
# ):
#     """
#     Generate recommendations using the proposed Adaptive
#     Multi-Criteria Admission Recommendation methodology.

#     Stage 1: Eligibility-aware filtering.
#     Stage 2: Adaptive multi-criteria scoring.
#     Stage 3: Explainable ranking.
#     """

#     programs = db.scalars(
#         select(Program)
#         .options(
#             joinedload(Program.college)
#             .joinedload(College.state)
#         )
#     ).unique().all()

#     recommendations = []

#     for program in programs:

#         # =====================================================
#         # STAGE 1: ELIGIBILITY FILTERING
#         # =====================================================

#         eligibility = check_eligibility(
#             db=db,
#             academic_record=academic_record,
#             program=program,
#             category=category,
#             entrance_exam=entrance_exam,
#         )

#         # Only eligible programs proceed to ranking.
#         if not eligibility["eligible"]:
#             continue

#         college = program.college

#         # =====================================================
#         # GET PROGRAM FEE
#         # =====================================================

#         fee_amount = db.scalar(
#             select(Fee.amount)
#             .where(
#                 Fee.program_id == program.id,
#                 Fee.college_id == college.id,
#             )
#             .order_by(Fee.id)
#         )

#         # =====================================================
#         # STAGE 2: ADAPTIVE MULTI-CRITERIA SCORING
#         # =====================================================

#         result = calculate_adaptive_match_score(
#             program=program,
#             college=college,
#             preference=preference,
#             fee_amount=fee_amount,
#         )

#         # =====================================================
#         # STAGE 3: EXPLAINABLE RECOMMENDATION
#         # =====================================================

#         reasons = []

#         if result["criterion_scores"]["branch"] == 1:
#             reasons.append(
#                 "Preferred branch matched."
#             )

#         if result["criterion_scores"]["state"] == 1:
#             reasons.append(
#                 "Preferred state matched."
#             )

#         if result["criterion_scores"]["city"] == 1:
#             reasons.append(
#                 "Preferred city matched."
#             )

#         if result["criterion_scores"]["budget"] == 1:
#             reasons.append(
#                 "Program is within the preferred budget."
#             )

#         if (
#             preference
#             and preference.hostel_required
#             and result["criterion_scores"]["hostel"] == 1
#         ):
#             reasons.append(
#                 "Required hostel facility is available."
#             )

#         if (
#             preference
#             and preference.government_college_preferred
#             and result["criterion_scores"]["government"] == 1
#         ):
#             reasons.append(
#                 "Government college preference matched."
#             )

#         recommendations.append(
#             {
#                 "college_id": college.id,
#                 "college_name": college.name,

#                 "program_id": program.id,
#                 "program_name": program.name,

#                 "branch": program.branch,
#                 "degree": program.degree,

#                 "state": (
#                     college.state.name
#                     if college.state
#                     else None
#                 ),

#                 "city": college.city,

#                 "fee": fee_amount,

#                 # Proposed methodology results
#                 "adaptive_score": result[
#                     "adaptive_score"
#                 ],

#                 "adaptive_weights": result[
#                     "weights"
#                 ],

#                 "criterion_scores": result[
#                     "criterion_scores"
#                 ],

#                 "reasons": reasons,

#                 "eligibility": eligibility,
#             }
#         )

#     # =========================================================
#     # HIGHEST ADAPTIVE SCORE FIRST
#     # =========================================================

#     recommendations.sort(
#         key=lambda item: item["adaptive_score"],
#         reverse=True,
#     )

#     return recommendations

from __future__ import annotations

from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.app.models import (
    AcademicRecord,
    College,
    Fee,
    Program,
    StudentPreference,
)
from backend.app.services.eligibility_service import (
    check_eligibility,
)


# ============================================================
# PREFERENCE MATCHING
# ============================================================

def _contains_preference(
    preference_value: str | None,
    actual_value: str | None,
) -> bool:
    """Check whether a value exists in a preference list."""

    if not preference_value or not actual_value:
        return False

    preferred_values = {
        value.strip().lower()
        for value in preference_value.split(",")
        if value.strip()
    }

    return actual_value.strip().lower() in preferred_values


# ============================================================
# BUDGET NORMALIZATION
# ============================================================

def normalize_budget_score(
    fee_amount: float | None,
    maximum_budget: float | None,
) -> float:
    """
    Calculate a normalized budget compatibility score
    between 0 and 1.
    """

    if maximum_budget is None:
        return 0.5

    if fee_amount is None or maximum_budget <= 0:
        return 0.0

    if fee_amount <= maximum_budget:
        return 1.0

    difference_ratio = (
        fee_amount - maximum_budget
    ) / maximum_budget

    return max(0.0, 1.0 - difference_ratio)


# ============================================================
# ADAPTIVE WEIGHT CALCULATION
# ============================================================

def calculate_adaptive_weights(
    preference,
) -> dict[str, float]:
    """
    Calculate criterion weights dynamically according to
    the preferences explicitly provided by the student.
    """

    raw_weights = {
        "branch": 1.0,
        "state": 1.0,
        "city": 0.5,
        "budget": 1.0,
        "hostel": 0.5,
        "government": 0.5,
    }

    if preference is not None:

        if preference.preferred_branches:
            raw_weights["branch"] = 3.0

        if preference.preferred_states:
            raw_weights["state"] = 2.5

        if preference.preferred_cities:
            raw_weights["city"] = 2.0

        if preference.maximum_budget is not None:
            raw_weights["budget"] = 3.0

        if preference.hostel_required:
            raw_weights["hostel"] = 2.0

        if preference.government_college_preferred:
            raw_weights["government"] = 2.0

    total = sum(raw_weights.values())

    return {
        key: value / total
        for key, value in raw_weights.items()
    }


# ============================================================
# CRITERION COMPATIBILITY SCORES
# ============================================================

def calculate_criterion_scores(
    program,
    college,
    preference,
    fee_amount: float | None,
) -> dict[str, float]:
    """
    Calculate normalized compatibility scores.
    Each score ranges from 0 to 1.
    """

    if preference is None:
        return {
            "branch": 0.5,
            "state": 0.5,
            "city": 0.5,
            "budget": 0.5,
            "hostel": 0.5,
            "government": 0.5,
        }

    branch_score = (
        1.0
        if _contains_preference(
            preference.preferred_branches,
            program.branch,
        )
        else 0.0
    )

    state_name = (
        college.state.name
        if getattr(college, "state", None)
        else None
    )

    state_score = (
        1.0
        if _contains_preference(
            preference.preferred_states,
            state_name,
        )
        else 0.0
    )

    city_score = (
        1.0
        if _contains_preference(
            preference.preferred_cities,
            college.city,
        )
        else 0.0
    )

    budget_score = normalize_budget_score(
        fee_amount,
        preference.maximum_budget,
    )

    hostel_score = (
        1.0
        if not preference.hostel_required
        or college.hostel_available
        else 0.0
    )

    ownership = (college.ownership or "").lower()

    is_government = (
        "government" in ownership
        or "govt" in ownership
    )

    government_score = (
        1.0
        if not preference.government_college_preferred
        or is_government
        else 0.0
    )

    return {
        "branch": branch_score,
        "state": state_score,
        "city": city_score,
        "budget": budget_score,
        "hostel": hostel_score,
        "government": government_score,
    }


# ============================================================
# ADAPTIVE MULTI-CRITERIA SCORE
# ============================================================

def calculate_adaptive_match_score(
    program,
    college,
    preference,
    fee_amount: float | None,
) -> dict[str, Any]:
    """
    Calculate the final adaptive recommendation score.

    Final Score =
    Sum of (criterion compatibility × adaptive criterion weight)

    The result is returned on a scale of 0 to 100.
    """

    weights = calculate_adaptive_weights(preference)

    criterion_scores = calculate_criterion_scores(
        program=program,
        college=college,
        preference=preference,
        fee_amount=fee_amount,
    )

    weighted_score = sum(
        weights[criterion]
        * criterion_scores[criterion]
        for criterion in weights
    )

    final_score = round(weighted_score * 100, 2)

    return {
        "adaptive_score": final_score,
        "weights": weights,
        "criterion_scores": criterion_scores,
    }


# ============================================================
# COMPLETE ADAPTIVE RECOMMENDATION PIPELINE
# ============================================================

def get_adaptive_recommendations(
    db: Session,
    academic_record: AcademicRecord,
    preference: StudentPreference | None = None,
    category: str = "General",
    entrance_exam: str | None = None,
):
    """
    Generate recommendations using the proposed methodology.

    Stage 1: Eligibility-aware filtering.
    Stage 2: Adaptive multi-criteria scoring.
    Stage 3: Explainable ranking.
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

        # STAGE 1: Eligibility filtering
        eligibility = check_eligibility(
            db=db,
            academic_record=academic_record,
            program=program,
            category=category,
            entrance_exam=entrance_exam,
        )

        if not eligibility["eligible"]:
            continue

        college = program.college

        # Get fee information
        fee_amount = db.scalar(
            select(Fee.amount)
            .where(
                Fee.program_id == program.id,
                Fee.college_id == college.id,
            )
            .order_by(Fee.id)
        )

        # STAGE 2: Adaptive scoring
        result = calculate_adaptive_match_score(
            program=program,
            college=college,
            preference=preference,
            fee_amount=fee_amount,
        )

        # STAGE 3: Generate explanations
        reasons = []

        if result["criterion_scores"]["branch"] == 1:
            reasons.append("Preferred branch matched.")

        if result["criterion_scores"]["state"] == 1:
            reasons.append("Preferred state matched.")

        if result["criterion_scores"]["city"] == 1:
            reasons.append("Preferred city matched.")

        if result["criterion_scores"]["budget"] == 1:
            reasons.append(
                "Program is within the preferred budget."
            )

        if (
            preference
            and preference.hostel_required
            and result["criterion_scores"]["hostel"] == 1
        ):
            reasons.append(
                "Required hostel facility is available."
            )

        if (
            preference
            and preference.government_college_preferred
            and result["criterion_scores"]["government"] == 1
        ):
            reasons.append(
                "Government college preference matched."
            )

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
                "adaptive_score": result["adaptive_score"],
                "adaptive_weights": result["weights"],
                "criterion_scores": result["criterion_scores"],
                "reasons": reasons,
                "eligibility": eligibility,
            }
        )

    # Highest score first
    recommendations.sort(
        key=lambda item: item["adaptive_score"],
        reverse=True,
    )

    return recommendations