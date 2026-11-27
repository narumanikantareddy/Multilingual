from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import (
    AcademicRecord,
    EligibilityRule,
    Program,
)


def check_eligibility(
    db: Session,
    academic_record: AcademicRecord,
    program: Program,
    category: str = "General",
    entrance_exam: str | None = None,
):
    """
    Evaluate a student's academic record against
    the eligibility rules for a program.
    """

    rule = db.scalar(
        select(EligibilityRule)
        .where(
            EligibilityRule.program_id == program.id,
            EligibilityRule.category == category,
        )
        .order_by(EligibilityRule.id)
    )

    if not rule:
        return {
            "eligible": False,
            "status": "NO_RULE_FOUND",
            "checks": {},
            "explanation": [
                "No applicable eligibility rule was found."
            ],
        }

    checks = {}
    explanations = []

    # --------------------------------------------------
    # 1. Qualification
    # --------------------------------------------------

    qualification_match = (
        academic_record.qualification.lower()
        == rule.qualification.lower()
    )

    checks["qualification"] = qualification_match

    if qualification_match:
        explanations.append(
            f"Qualification requirement satisfied: "
            f"{rule.qualification}."
        )
    else:
        explanations.append(
            f"Qualification requirement not satisfied. "
            f"Required: {rule.qualification}; "
            f"Provided: {academic_record.qualification}."
        )

    # --------------------------------------------------
    # 2. Percentage
    # --------------------------------------------------

    percentage_match = True

    if rule.minimum_percentage is not None:

        if academic_record.percentage is None:
            percentage_match = False

            explanations.append(
                "Percentage information is missing."
            )

        elif academic_record.percentage >= rule.minimum_percentage:
            percentage_match = True

            explanations.append(
                f"Percentage requirement satisfied: "
                f"{academic_record.percentage}% "
                f"(minimum {rule.minimum_percentage}%)."
            )

        else:
            percentage_match = False

            explanations.append(
                f"Percentage requirement not satisfied: "
                f"{academic_record.percentage}% "
                f"(minimum {rule.minimum_percentage}%)."
            )

    checks["percentage"] = percentage_match

    # --------------------------------------------------
    # 3. Required subjects
    # --------------------------------------------------

    subjects_match = True

    if rule.required_subjects:

        required_subjects = {
            subject.strip().lower()
            for subject in rule.required_subjects.split(",")
        }

        if academic_record.subjects:
            student_subjects = {
                subject.strip().lower()
                for subject in academic_record.subjects.split(",")
            }

            missing_subjects = (
                required_subjects - student_subjects
            )

            if missing_subjects:
                subjects_match = False

                explanations.append(
                    "Missing required subjects: "
                    + ", ".join(sorted(missing_subjects))
                )

            else:
                explanations.append(
                    "All required subjects are present."
                )

        else:
            subjects_match = False

            explanations.append(
                "Subject information is missing."
            )

    checks["subjects"] = subjects_match

    # --------------------------------------------------
    # 4. Entrance examination
    # --------------------------------------------------

    entrance_exam_match = True

    if rule.entrance_exam:

        if entrance_exam is None:
            entrance_exam_match = False

            explanations.append(
                f"Entrance examination information is missing. "
                f"Required: {rule.entrance_exam}."
            )

        elif (
            entrance_exam.lower()
            == rule.entrance_exam.lower()
        ):
            explanations.append(
                f"Entrance examination requirement satisfied: "
                f"{rule.entrance_exam}."
            )

        else:
            entrance_exam_match = False

            explanations.append(
                f"Entrance examination requirement not satisfied. "
                f"Required: {rule.entrance_exam}; "
                f"Provided: {entrance_exam}."
            )

    checks["entrance_exam"] = entrance_exam_match

    # --------------------------------------------------
    # Final decision
    # --------------------------------------------------

    eligible = all(checks.values())

    if eligible:
        status = "ELIGIBLE"
    else:
        status = "NOT_ELIGIBLE"

    return {
        "eligible": eligible,
        "status": status,
        "program_id": program.id,
        "program_name": program.name,
        "checks": checks,
        "explanation": explanations,
    }