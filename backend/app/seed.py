import json
from pathlib import Path

from sqlalchemy import select

from backend.app.database import SessionLocal
#from backend.app.models import State, College, Program
from backend.app.models import (
    State,
    College,
    Program,
    EligibilityRule,
)


BASE_DIR = Path(__file__).resolve().parents[2]
SEED_DIR = BASE_DIR / "data" / "seed"


def load_json(filename):
    file_path = SEED_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def seed_states(db):
    states = load_json("states.json")

    for data in states:
        existing_state = db.scalar(
            select(State).where(State.code == data["code"])
        )

        if existing_state:
            continue

        state = State(
            name=data["name"],
            code=data["code"],
        )

        db.add(state)

    db.commit()


def seed_colleges(db):
    colleges = load_json("colleges.json")

    for data in colleges:
        existing_college = db.scalar(
            select(College).where(College.code == data["code"])
        )

        if existing_college:
            continue

        state = db.scalar(
            select(State).where(State.code == data["state_code"])
        )

        if not state:
            print(
                f"Skipping college {data['name']}: "
                f"state {data['state_code']} not found."
            )
            continue

        college = College(
            name=data["name"],
            code=data["code"],
            description=data.get("description"),
            state_id=state.id,
            district=data.get("district"),
            city=data.get("city"),
            college_type=data.get("college_type"),
            ownership=data.get("ownership"),
            website=data.get("website"),
            hostel_available=data.get("hostel_available", False),
            transport_available=data.get("transport_available", False),
        )

        db.add(college)

    db.commit()


def seed_programs(db):
    programs = load_json("programs.json")

    for data in programs:

        college = db.scalar(
            select(College).where(
                College.code == data["college_code"]
            )
        )

        if not college:
            print(
                f"Skipping program {data['name']}: "
                f"college {data['college_code']} not found."
            )
            continue

        existing_program = db.scalar(
            select(Program).where(
                Program.college_id == college.id,
                Program.name == data["name"],
            )
        )

        if existing_program:
            continue

        program = Program(
            college_id=college.id,
            name=data["name"],
            degree=data["degree"],
            branch=data.get("branch"),
            duration_years=data.get("duration_years"),
            total_seats=data.get("total_seats"),
        )

        db.add(program)

    db.commit()
def seed_eligibility_rules(db):
    rules = load_json("eligibility_rules.json")

    for data in rules:

        existing_rule = db.scalar(
            select(EligibilityRule).where(
                EligibilityRule.program_id == data["program_id"],
                EligibilityRule.qualification == data["qualification"],
                EligibilityRule.category == data["category"],
            )
        )

        if existing_rule:
            continue

        rule = EligibilityRule(
            program_id=data["program_id"],
            qualification=data["qualification"],
            minimum_percentage=data.get("minimum_percentage"),
            minimum_cgpa=data.get("minimum_cgpa"),
            maximum_age=data.get("maximum_age"),
            required_subjects=data.get("required_subjects"),
            entrance_exam=data.get("entrance_exam"),
            category=data.get("category"),
            admission_type=data.get("admission_type"),
            nationality_requirement=data.get(
                "nationality_requirement"
            ),
            rule_description=data.get("rule_description"),
            valid_from=data.get("valid_from"),
            valid_until=data.get("valid_until"),
            source_document=data.get("source_document"),
        )

        db.add(rule)

    db.commit()

def main():
    db = SessionLocal()

    try:
        print("Starting database seed...")

        seed_states(db)
        print("✓ States seeded")

        seed_colleges(db)
        print("✓ Colleges seeded")

        seed_programs(db)
        print("✓ Programs seeded")

        seed_eligibility_rules(db)
        print("✓ Eligibility rules seeded")

        print("Database seed completed successfully.")

    except Exception as error:
        db.rollback()
        print(f"Seed failed: {error}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()