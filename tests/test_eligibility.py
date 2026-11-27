from backend.app.services.eligibility_service import check_eligibility


def test_eligibility_engine(db_session, program, academic_record):

    result = check_eligibility(
        db=db_session,
        academic_record=academic_record,
        program=program,
        category="General",
        entrance_exam="JEE Main",
    )

    assert result["eligible"] is True
    assert result["status"] == "ELIGIBLE"

    assert result["checks"]["qualification"] is True
    assert result["checks"]["percentage"] is True
    assert result["checks"]["subjects"] is True
    assert result["checks"]["entrance_exam"] is True