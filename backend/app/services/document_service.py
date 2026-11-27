

# ============================================================
# DOCUMENT CHECKLIST SERVICE
# ============================================================


def build_admission_document_definitions(
    *,
    academic_record=None,
    category="General",
    entrance_exam=None,
    family_income=None,
):
    """
    Build the admission document definitions required for the
    student's current admission profile.

    This function only defines which documents are required.
    Actual student document status is applied separately.
    """

    documents = []

    # --------------------------------------------------------
    # Basic identity document
    # --------------------------------------------------------

    documents.append({
        "document_type": "Identity Proof",
        "required": True,
        "description": (
            "A valid government-issued identity proof such as "
            "Aadhaar or another accepted ID."
        ),
    })

    # --------------------------------------------------------
    # 10th / SSC certificate
    # --------------------------------------------------------

    documents.append({
        "document_type": "10th / SSC Certificate",
        "required": True,
        "description": (
            "10th standard certificate or equivalent proof "
            "of date of birth and qualification."
        ),
    })

    # --------------------------------------------------------
    # 10th / SSC marksheet
    # --------------------------------------------------------

    documents.append({
        "document_type": "10th / SSC Marksheet",
        "required": True,
        "description": (
            "10th standard marksheet showing academic performance."
        ),
    })

    # --------------------------------------------------------
    # 12th / Intermediate documents
    # --------------------------------------------------------

    if academic_record is not None:
        qualification = (
            academic_record.qualification or ""
        ).lower()

        is_12th_qualification = (
            "12" in qualification
            or "intermediate" in qualification
            or "hsc" in qualification
            or "higher secondary" in qualification
        )

        if is_12th_qualification:
            documents.append({
                "document_type": "12th / Intermediate Certificate",
                "required": True,
                "description": (
                    "12th standard or Intermediate certificate."
                ),
            })

            documents.append({
                "document_type": "12th / Intermediate Marksheet",
                "required": True,
                "description": (
                    "12th standard or Intermediate marksheet "
                    "showing subjects and percentage."
                ),
            })

    # --------------------------------------------------------
    # Entrance examination document
    # --------------------------------------------------------

    if entrance_exam:
        documents.append({
            "document_type": f"{entrance_exam} Scorecard",
            "required": True,
            "description": (
                f"Valid scorecard or result document for "
                f"{entrance_exam}."
            ),
        })

    # --------------------------------------------------------
    # Transfer / migration certificate
    # --------------------------------------------------------

    documents.append({
        "document_type": "Transfer Certificate",
        "required": True,
        "description": (
            "Transfer certificate issued by the previous "
            "educational institution."
        ),
    })

    documents.append({
        "document_type": "Migration Certificate",
        "required": False,
        "description": (
            "Migration certificate if required by the admitting "
            "institution or board."
        ),
    })

    # --------------------------------------------------------
    # Category certificate
    # --------------------------------------------------------

    if category and category.lower() != "general":
        documents.append({
            "document_type": "Category Certificate",
            "required": True,
            "description": (
                f"Valid {category} category certificate, "
                "if applicable."
            ),
        })

    # --------------------------------------------------------
    # Income certificate
    # --------------------------------------------------------

    if family_income is not None:
        documents.append({
            "document_type": "Income Certificate",
            "required": True,
            "description": (
                "Valid family income certificate for admission "
                "or scholarship verification."
            ),
        })

    # --------------------------------------------------------
    # Passport-size photographs
    # --------------------------------------------------------

    documents.append({
        "document_type": "Passport-size Photographs",
        "required": True,
        "description": (
            "Recent passport-size photographs in the format "
            "required by the institution."
        ),
    })

    # --------------------------------------------------------
    # Additional academic documents
    # --------------------------------------------------------

    documents.append({
        "document_type": "Academic Marksheets",
        "required": True,
        "description": (
            "Available academic marksheets required for "
            "admission verification."
        ),
    })

    return documents


def build_document_checklist(
    *,
    academic_record=None,
    category="General",
    entrance_exam=None,
    family_income=None,
    student_documents=None,
):
    """
    Build a personalized admission document checklist.

    If existing StudentDocument records are provided, their
    statuses are used instead of marking every document as
    Pending.
    """

    document_definitions = build_admission_document_definitions(
        academic_record=academic_record,
        category=category,
        entrance_exam=entrance_exam,
        family_income=family_income,
    )

    # --------------------------------------------------------
    # Existing student documents
    # --------------------------------------------------------

    student_documents = student_documents or []

    existing_documents = {
        document.document_type: document
        for document in student_documents
    }

    documents = []

    # --------------------------------------------------------
    # Apply stored student document status
    # --------------------------------------------------------

    for definition in document_definitions:
        document_type = definition["document_type"]

        existing_document = existing_documents.get(
            document_type
        )

        status = (
            existing_document.status
            if existing_document is not None
            else "Pending"
        )

        document_data = {
            "document_type": document_type,
            "status": status,
            "required": definition["required"],
            "description": definition["description"],
        }

        # Include database information when available.
        if existing_document is not None:
            document_data["id"] = existing_document.id
            document_data["uploaded_at"] = (
                existing_document.uploaded_at.isoformat()
                if existing_document.uploaded_at
                else None
            )

        documents.append(document_data)

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    return {
        "total_documents": len(documents),
        "required_documents": sum(
            1
            for document in documents
            if document["required"]
        ),
        "completed_documents": sum(
            1
            for document in documents
            if (
                document["required"]
                and document["status"].lower() == "completed"
            )
        ),
        "documents": documents,
    }
