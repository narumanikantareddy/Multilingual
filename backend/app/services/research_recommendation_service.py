from __future__ import annotations

from typing import Any


def _contains_preference(
    preference_value: str | None,
    actual_value: str | None,
) -> bool:
    """
    Check whether an actual value exists in a comma-separated
    student preference list.
    """

    if not preference_value or not actual_value:
        return False

    preferred_values = {
        value.strip().lower()
        for value in preference_value.split(",")
        if value.strip()
    }

    return actual_value.strip().lower() in preferred_values


def normalize_budget_score(
    fee_amount: float | None,
    maximum_budget: float | None,
) -> float:
    """
    Calculate a normalized budget compatibility score
    between 0 and 1.

    A value of 1 means the fee is comfortably within
    the student's budget.
    """

    if maximum_budget is None:
        return 0.5

    if fee_amount is None:
        return 0.0

    if maximum_budget <= 0:
        return 0.0

    if fee_amount <= maximum_budget:
        return 1.0

    # Gradually reduce the score when the fee exceeds
    # the preferred budget.
    difference_ratio = (
        fee_amount - maximum_budget
    ) / maximum_budget

    return max(0.0, 1.0 - difference_ratio)


def calculate_adaptive_weights(
    preference,
) -> dict[str, float]:
    """
    Calculate adaptive criterion weights based on the
    information provided by the student.

    Only preferences that are explicitly provided receive
    higher importance. The final weights are normalized
    so that their total equals 1.
    """

    raw_weights = {
        "branch": 1.0,
        "state": 1.0,
        "city": 0.5,
        "budget": 1.0,
        "hostel": 0.5,
        "government": 0.5,
    }

    if preference is None:
        total = sum(raw_weights.values())

        return {
            key: value / total
            for key, value in raw_weights.items()
        }

    # Increase importance when the student explicitly
    # provides a preference for that criterion.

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


def calculate_criterion_scores(
    program,
    college,
    preference,
    fee_amount: float | None,
) -> dict[str, float]:
    """
    Calculate normalized compatibility scores for each
    recommendation criterion.

    Every score is between 0 and 1.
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
        fee_amount=fee_amount,
        maximum_budget=preference.maximum_budget,
    )

    if preference.hostel_required:
        hostel_score = (
            1.0
            if college.hostel_available
            else 0.0
        )
    else:
        hostel_score = 1.0

    ownership = (
        college.ownership or ""
    ).lower()

    is_government = (
        "government" in ownership
        or "govt" in ownership
    )

    if preference.government_college_preferred:
        government_score = (
            1.0 if is_government else 0.0
        )
    else:
        government_score = 1.0

    return {
        "branch": branch_score,
        "state": state_score,
        "city": city_score,
        "budget": budget_score,
        "hostel": hostel_score,
        "government": government_score,
    }


def calculate_adaptive_match_score(
    program,
    college,
    preference,
    fee_amount: float | None,
) -> dict[str, Any]:
    """
    Proposed adaptive multi-criteria recommendation method.

    The final score is calculated using:

        Final Score =
        sum(criterion compatibility × adaptive criterion weight)

    The score is returned on a 0-100 scale.
    """

    weights = calculate_adaptive_weights(
        preference
    )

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

    final_score = round(
        weighted_score * 100,
        2,
    )

    return {
        "adaptive_score": final_score,
        "weights": weights,
        "criterion_scores": criterion_scores,
    }