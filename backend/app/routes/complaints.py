
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from backend.app.core.database import get_db
from backend.app.core.security import get_current_user
from backend.app.models import Complaint, ComplaintStatusHistory, IssueCategory, User
from backend.app.schemas.complaint import ComplaintCreate, ComplaintResponse


router = APIRouter(prefix="/complaints", tags=["Complaints"])


@router.post(
    "",
    response_model=ComplaintResponse,
    status_code=status.HTTP_201_CREATED,
)
def submit_complaint(
    complaint_data: ComplaintCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if complaint_data.category_id is not None:
        category = db.get(IssueCategory, complaint_data.category_id)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Complaint category not found.",
            )

    complaint = Complaint(
        user_id=current_user.id,
        category_id=complaint_data.category_id,
        title=complaint_data.title,
        description=complaint_data.description,
        location=complaint_data.location,
    )

    db.add(complaint)
    db.flush()
    db.refresh(complaint)

    history = ComplaintStatusHistory(
        complaint_id=complaint.id,
        changed_by=current_user.id,
        old_status=None,
        new_status=complaint.status,
        remarks="Complaint submitted.",
    )

    db.add(history)
    db.commit()

    saved_complaint = db.scalar(
        select(Complaint)
        .options(selectinload(Complaint.status_history))
        .where(Complaint.id == complaint.id)
    )

    return saved_complaint


@router.get("", response_model=list[ComplaintResponse])
def get_my_complaints(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    statement = (
        select(Complaint)
        .options(selectinload(Complaint.status_history))
        .where(Complaint.user_id == current_user.id)
        .order_by(Complaint.created_at.desc(), Complaint.id.desc())
    )

    return db.scalars(statement).all()


@router.get(
    "/{complaint_id}",
    response_model=ComplaintResponse,
)
def get_complaint(
    complaint_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    statement = (
        select(Complaint)
        .options(selectinload(Complaint.status_history))
        .where(
            Complaint.id == complaint_id,
            Complaint.user_id == current_user.id,
        )
    )

    complaint = db.scalar(statement)

    if complaint is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Complaint not found.",
        )

    return complaint
