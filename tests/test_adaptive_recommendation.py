from backend.app.services.adaptive_recommendation_service import (
    calculate_adaptive_match_score,
)


class MockState:
    def __init__(self, name):
        self.name = name


class MockCollege:
    def __init__(
        self,
        state_name,
        city,
        hostel_available,
        ownership,
    ):
        self.state = MockState(state_name)
        self.city = city
        self.hostel_available = hostel_available
        self.ownership = ownership


class MockProgram:
    def __init__(self, branch):
        self.branch = branch


class MockPreference:
    def __init__(
        self,
        preferred_branches,
        preferred_states,
        preferred_cities,
        maximum_budget,
        hostel_required,
        government_college_preferred,
    ):
        self.preferred_branches = preferred_branches
        self.preferred_states = preferred_states
        self.preferred_cities = preferred_cities
        self.maximum_budget = maximum_budget
        self.hostel_required = hostel_required
        self.government_college_preferred = (
            government_college_preferred
        )


def test_adaptive_recommendation_score():

    program = MockProgram(
        branch="CSE"
    )

    college = MockCollege(
        state_name="Andhra Pradesh",
        city="Test City",
        hostel_available=True,
        ownership="Government",
    )

    preference = MockPreference(
        preferred_branches="CSE",
        preferred_states="Andhra Pradesh",
        preferred_cities="Test City",
        maximum_budget=100000,
        hostel_required=True,
        government_college_preferred=True,
    )

    result = calculate_adaptive_match_score(
        program=program,
        college=college,
        preference=preference,
        fee_amount=85000,
    )

    print("\nAdaptive recommendation result:")
    print(result)

    assert result["adaptive_score"] == 100.0

    assert round(
        sum(result["weights"].values()),
        5,
    ) == 1.0