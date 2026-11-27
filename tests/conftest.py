import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.models import (
    Base,
    Program,
    AcademicRecord,
    EligibilityRule,
)


TEST_DATABASE_URL = "sqlite:///:memory:"


@pytest.fixture
def db_session():

    engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
    )

    Base.metadata.create_all(engine)

    TestingSessionLocal = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False,
    )

    db = TestingSessionLocal()

    yield db

    db.close()
    Base.metadata.drop_all(engine)


@pytest.fixture
def program(db_session):

    program = Program(
        name="Computer Science and Engineering",
        degree="B.Tech",
        branch="CSE",
        duration_years=4,
        total_seats=60,
        college_id=1,
    )

    db_session.add(program)
    db_session.commit()
    db_session.refresh(program)

    rule = EligibilityRule(
        program_id=program.id,
        qualification="12th",
        minimum_percentage=60,
        required_subjects="Mathematics,Physics",
        entrance_exam="JEE Main",
        category="General",
        admission_type="Engineering",
        nationality_requirement="Indian",
        rule_description="Test eligibility rule",
        source_document="TEST_DATA",
    )

    db_session.add(rule)
    db_session.commit()

    return program


@pytest.fixture
def academic_record(db_session):

    record = AcademicRecord(
        student_id=1,
        qualification="12th",
        board="Test Board",
        institution="Test School",
        passing_year=2026,
        percentage=75,
        subjects="Mathematics,Physics,Chemistry",
    )

    db_session.add(record)
    db_session.commit()
    db_session.refresh(record)

    return record