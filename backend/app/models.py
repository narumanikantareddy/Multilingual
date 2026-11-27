
        





from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database import Base


# ============================================================
# STATE
# ============================================================

class State(Base):
    __tablename__ = "states"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    code: Mapped[str] = mapped_column(
        String(10),
        unique=True,
        nullable=False
    )

    colleges: Mapped[list["College"]] = relationship(
        back_populates="state"
    )


# ============================================================
# COLLEGE
# ============================================================

class College(Base):
    __tablename__ = "colleges"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    code: Mapped[str | None] = mapped_column(
        String(50),
        unique=True
    )

    description: Mapped[str | None] = mapped_column(
        Text
    )

    state_id: Mapped[int] = mapped_column(
        ForeignKey("states.id"),
        nullable=False
    )

    district: Mapped[str | None] = mapped_column(
        String(100)
    )

    city: Mapped[str | None] = mapped_column(
        String(100)
    )

    college_type: Mapped[str | None] = mapped_column(
        String(50)
    )

    ownership: Mapped[str | None] = mapped_column(
        String(50)
    )

    website: Mapped[str | None] = mapped_column(
        String(500)
    )

    hostel_available: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    transport_available: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    latitude: Mapped[float | None]

    longitude: Mapped[float | None]

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationships
    # --------------------------------------------------------

    state: Mapped["State"] = relationship(
        back_populates="colleges"
    )

    programs: Mapped[list["Program"]] = relationship(
        back_populates="college",
        cascade="all, delete-orphan"
    )


# ============================================================
# PROGRAM
# ============================================================

class Program(Base):
    __tablename__ = "programs"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    college_id: Mapped[int] = mapped_column(
        ForeignKey("colleges.id"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    degree: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    branch: Mapped[str | None] = mapped_column(
        String(255)
    )

    duration_years: Mapped[float | None]

    total_seats: Mapped[int | None]

    # --------------------------------------------------------
    # College relationship
    # --------------------------------------------------------

    college: Mapped["College"] = relationship(
        back_populates="programs"
    )

    # --------------------------------------------------------
    # Fee relationship
    # IMPORTANT:
    # Chat service uses Program.fees
    # --------------------------------------------------------

    fees: Mapped[list["Fee"]] = relationship(
        back_populates="program",
        cascade="all, delete-orphan"
    )

    # --------------------------------------------------------
    # Eligibility relationship
    # --------------------------------------------------------

    eligibility_rules: Mapped[list["EligibilityRule"]] = relationship(
        back_populates="program",
        cascade="all, delete-orphan"
    )

    # --------------------------------------------------------
    # Admission event relationship
    # --------------------------------------------------------

    admission_events: Mapped[list["AdmissionEvent"]] = relationship(
        back_populates="program",
        cascade="all, delete-orphan"
    )


# ============================================================
# USER
# ============================================================

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(30),
        default="student",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    student_profile: Mapped["StudentProfile | None"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )


# ============================================================
# STUDENT PROFILE
# ============================================================

class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    preferred_language: Mapped[str] = mapped_column(
        String(50),
        default="English"
    )

    state: Mapped[str | None] = mapped_column(
        String(100)
    )

    city: Mapped[str | None] = mapped_column(
        String(100)
    )

    category: Mapped[str | None] = mapped_column(
        String(50)
    )

    annual_family_income: Mapped[float | None]

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationships
    # --------------------------------------------------------

    user: Mapped["User"] = relationship(
        back_populates="student_profile"
    )

    academic_records: Mapped[list["AcademicRecord"]] = relationship(
        back_populates="student",
        cascade="all, delete-orphan"
    )

    documents: Mapped[list["StudentDocument"]] = relationship(
        back_populates="student",
        cascade="all, delete-orphan"
    )


# ============================================================
# ACADEMIC RECORD
# ============================================================

class AcademicRecord(Base):
    __tablename__ = "academic_records"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        ForeignKey("student_profiles.id"),
        nullable=False
    )

    qualification: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    board: Mapped[str | None] = mapped_column(
        String(150)
    )

    institution: Mapped[str | None] = mapped_column(
        String(255)
    )

    passing_year: Mapped[int | None]

    percentage: Mapped[float | None]

    cgpa: Mapped[float | None]

    subjects: Mapped[str | None] = mapped_column(
        Text
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationship
    # --------------------------------------------------------

    student: Mapped["StudentProfile"] = relationship(
        back_populates="academic_records"
    )


# ============================================================
# STUDENT DOCUMENT
# ============================================================

class StudentDocument(Base):
    __tablename__ = "student_documents"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        ForeignKey("student_profiles.id"),
        nullable=False
    )

    document_type: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="Pending",
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text
    )

    uploaded_at: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationship
    # --------------------------------------------------------

    student: Mapped["StudentProfile"] = relationship(
        back_populates="documents"
    )


# ============================================================
# ELIGIBILITY RULE
# ============================================================

class EligibilityRule(Base):
    __tablename__ = "eligibility_rules"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    program_id: Mapped[int] = mapped_column(
        ForeignKey("programs.id"),
        nullable=False
    )

    qualification: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    minimum_percentage: Mapped[float | None]

    minimum_cgpa: Mapped[float | None]

    maximum_age: Mapped[int | None]

    required_subjects: Mapped[str | None] = mapped_column(
        Text
    )

    entrance_exam: Mapped[str | None] = mapped_column(
        String(100)
    )

    category: Mapped[str | None] = mapped_column(
        String(100)
    )

    admission_type: Mapped[str | None] = mapped_column(
        String(100)
    )

    nationality_requirement: Mapped[str | None] = mapped_column(
        String(100)
    )

    rule_description: Mapped[str | None] = mapped_column(
        Text
    )

    valid_from: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    valid_until: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    source_document: Mapped[str | None] = mapped_column(
        String(500)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Program relationship
    # --------------------------------------------------------

    program: Mapped["Program"] = relationship(
        back_populates="eligibility_rules"
    )


# ============================================================
# FEE
# ============================================================

class Fee(Base):
    __tablename__ = "fees"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    college_id: Mapped[int] = mapped_column(
        ForeignKey("colleges.id"),
        nullable=False
    )

    program_id: Mapped[int] = mapped_column(
        ForeignKey("programs.id"),
        nullable=False
    )

    academic_year: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    fee_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    amount: Mapped[float] = mapped_column(
        nullable=False
    )

    category: Mapped[str | None] = mapped_column(
        String(100)
    )

    source_document: Mapped[str | None] = mapped_column(
        String(500)
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationships
    # --------------------------------------------------------

    college: Mapped["College"] = relationship()

    program: Mapped["Program"] = relationship(
        back_populates="fees"
    )


# ============================================================
# SCHOLARSHIP
# ============================================================

class Scholarship(Base):
    __tablename__ = "scholarships"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    provider: Mapped[str | None] = mapped_column(
        String(255)
    )

    description: Mapped[str | None] = mapped_column(
        Text
    )

    minimum_percentage: Mapped[float | None]

    maximum_family_income: Mapped[float | None]

    eligible_categories: Mapped[str | None] = mapped_column(
        Text
    )

    eligible_programs: Mapped[str | None] = mapped_column(
        Text
    )

    application_deadline: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    website: Mapped[str | None] = mapped_column(
        String(500)
    )

    source_document: Mapped[str | None] = mapped_column(
        String(500)
    )

    valid_from: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    valid_until: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


# ============================================================
# ADMISSION EVENT
# ============================================================

class AdmissionEvent(Base):
    __tablename__ = "admission_events"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    college_id: Mapped[int] = mapped_column(
        ForeignKey("colleges.id"),
        nullable=False
    )

    program_id: Mapped[int] = mapped_column(
        ForeignKey("programs.id"),
        nullable=False
    )

    event_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    academic_year: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    start_date: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    end_date: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    description: Mapped[str | None] = mapped_column(
        Text
    )

    source_document: Mapped[str | None] = mapped_column(
        String(500)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationships
    # --------------------------------------------------------

    college: Mapped["College"] = relationship()

    program: Mapped["Program"] = relationship(
        back_populates="admission_events"
    )


# ============================================================
# STUDENT PREFERENCE
# ============================================================

class StudentPreference(Base):
    __tablename__ = "student_preferences"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        ForeignKey("student_profiles.id"),
        unique=True,
        nullable=False
    )

    preferred_degree: Mapped[str | None] = mapped_column(
        String(100)
    )

    preferred_branches: Mapped[str | None] = mapped_column(
        Text
    )

    preferred_states: Mapped[str | None] = mapped_column(
        Text
    )

    preferred_cities: Mapped[str | None] = mapped_column(
        Text
    )

    maximum_budget: Mapped[float | None]

    hostel_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    government_college_preferred: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    distance_preference: Mapped[str | None] = mapped_column(
        String(100)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # --------------------------------------------------------
    # Relationship
    # --------------------------------------------------------

    student: Mapped["StudentProfile"] = relationship()