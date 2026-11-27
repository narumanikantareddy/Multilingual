from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import Scholarship


def _matches_list(
    value: str | None,
    target: str,
) -> bool:
    """
    Check whether target exists in a comma-separated database field.
    """

    if not value:
        return False

    values = {
        item.strip().lower()
        for item in value.split(",")
        if item.strip()
    }

    return target.strip().lower() in values


def check_scholarship_eligibility(
    scholarship: Scholarship,
    percentage: float,
    category: str,
    program: str,
    family_income: float | None = None,
):
    """
    Determine whether a student matches a scholarship.
    """

    checks = {}
    reasons = []

    # ---------------------------------------------
    # 1. Percentage
    # ---------------------------------------------

    percentage_match = True

    if scholarship.minimum_percentage is not None:
        percentage_match = (
            percentage >= scholarship.minimum_percentage
        )

        if percentage_match:
            reasons.append(
                f"Percentage requirement satisfied: "
                f"{percentage}% "
                f"(minimum {scholarship.minimum_percentage}%)."
            )
        else:
            reasons.append(
                f"Percentage requirement not satisfied: "
                f"{percentage}% "
                f"(minimum {scholarship.minimum_percentage}%)."
            )

    checks["percentage"] = percentage_match

    # ---------------------------------------------
    # 2. Family income
    # ---------------------------------------------

    income_match = True

    if scholarship.maximum_family_income is not None:

        if family_income is None:
            income_match = False

            reasons.append(
                "Family income information is missing."
            )

        elif family_income <= scholarship.maximum_family_income:
            reasons.append(
                f"Family income requirement satisfied: "
                f"{family_income} "
                f"(maximum {scholarship.maximum_family_income})."
            )

        else:
            income_match = False

            reasons.append(
                f"Family income requirement not satisfied: "
                f"{family_income} "
                f"(maximum {scholarship.maximum_family_income})."
            )

    checks["family_income"] = income_match

    # ---------------------------------------------
    # 3. Category
    # ---------------------------------------------

    category_match = True

    if scholarship.eligible_categories:

        category_match = _matches_list(
            scholarship.eligible_categories,
            category,
        )

        if category_match:
            reasons.append(
                f"Category requirement satisfied: {category}."
            )
        else:
            reasons.append(
                f"Category {category} is not listed as eligible."
            )

    checks["category"] = category_match

    # ---------------------------------------------
    # 4. Program
    # ---------------------------------------------

    program_match = True

    if scholarship.eligible_programs:

        program_match = _matches_list(
            scholarship.eligible_programs,
            program,
        )

        if program_match:
            reasons.append(
                f"Program requirement satisfied: {program}."
            )
        else:
            reasons.append(
                f"Program {program} is not listed as eligible."
            )

    checks["program"] = program_match

    # ---------------------------------------------
    # 5. Deadline
    # ---------------------------------------------

    deadline_valid = True

    if scholarship.application_deadline:

        deadline_valid = (
            scholarship.application_deadline >= datetime.now()
        )

        if deadline_valid:
            reasons.append(
                "Scholarship application deadline has not passed."
            )
        else:
            reasons.append(
                "Scholarship application deadline has passed."
            )

    checks["deadline"] = deadline_valid

    # ---------------------------------------------
    # Final decision
    # ---------------------------------------------

    eligible = all(checks.values())

    return {
        "eligible": eligible,
        "checks": checks,
        "reasons": reasons,
    }


def get_matching_scholarships(
    db: Session,
    percentage: float,
    category: str,
    program: str,
    family_income: float | None = None,
):
    """
    Return scholarships matching the student's profile.
    """

    scholarships = db.scalars(
        select(Scholarship)
    ).all()

    matches = []

    for scholarship in scholarships:

        result = check_scholarship_eligibility(
            scholarship=scholarship,
            percentage=percentage,
            category=category,
            program=program,
            family_income=family_income,
        )

        if not result["eligible"]:
            continue

        matches.append(
            {
                "scholarship_id": scholarship.id,
                "name": scholarship.name,
                "provider": scholarship.provider,
                "description": scholarship.description,
                "application_deadline": (
                    scholarship.application_deadline
                ),
                "website": scholarship.website,
                "reasons": result["reasons"],
                "checks": result["checks"],
            }
        )

    # Earliest deadline first
    matches.sort(
        key=lambda item: (
            item["application_deadline"]
            if item["application_deadline"]
            else datetime.max
        )
    )

    return matches