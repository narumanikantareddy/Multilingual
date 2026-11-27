from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import StudentDocument


router = APIRouter(
    prefix="/documents",
    tags=["Student Documents"],
)


class DocumentStatusUpdate(BaseModel):
    status: str


@router.patch("/{document_id}")
def update_document_status(
    document_id: int,
    request: DocumentStatusUpdate,
    db: Session = Depends(get_db),
):
    document = db.get(StudentDocument, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Student document not found",
        )

    allowed_statuses = {
        "Pending",
        "Completed",
    }

    if request.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail=(
                "Invalid document status. "
                "Use 'Pending' or 'Completed'."
            ),
        )

    document.status = request.status

    if request.status == "Completed":
        from datetime import datetime

        document.uploaded_at = datetime.utcnow()
    else:
        document.uploaded_at = None

    db.commit()
    db.refresh(document)

    return {
        "id": document.id,
        "student_id": document.student_id,
        "document_type": document.document_type,
        "status": document.status,
        "uploaded_at": (
            document.uploaded_at.isoformat()
            if document.uploaded_at
            else None
        ),
    }