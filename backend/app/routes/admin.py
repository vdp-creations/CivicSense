
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from backend.app.core.database import get_db
from backend.app.core.security import get_current_admin
from backend.app.models import Complaint, ComplaintStatusHistory, User
from backend.app.schemas.admin import ComplaintStatusUpdate
from backend.app.schemas.complaint import ComplaintResponse


router = APIRouter(prefix="/admin", tags=["Administration"])


@router.get("/complaints", response_model=list[ComplaintResponse])
def get_all_complaints(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin),
):
    statement = (
        select(Complaint)
        .options(selectinload(Complaint.status_history))
        .order_by(Complaint.created_at.desc(), Complaint.id.desc())
    )

    return db.scalars(statement).all()


@router.patch(
    "/complaints/{complaint_id}/status",
    response_model=ComplaintResponse,
)
def update_complaint_status(
    complaint_id: int,
    status_data: ComplaintStatusUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin),
):
    complaint = db.get(Complaint, complaint_id)

    if complaint is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Complaint not found.",
        )

    old_status = complaint.status
    new_status = status_data.status

    if old_status is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Complaint has no current status.",
        )

    if old_status == new_status:
        latest_history = db.scalar(
            select(ComplaintStatusHistory)
            .where(
                ComplaintStatusHistory.complaint_id == complaint.id
            )
            .order_by(
                ComplaintStatusHistory.changed_at.desc(),
                ComplaintStatusHistory.id.desc(),
            )
            .limit(1)
        )

        if latest_history is None or latest_history.new_status != new_status:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="The latest status history cannot be updated.",
            )

        latest_history.remarks = status_data.remarks

    else:
        history = ComplaintStatusHistory(
            complaint_id=complaint.id,
            changed_by=current_admin.id,
            old_status=old_status,
            new_status=new_status,
            remarks=status_data.remarks,
        )

        complaint.status = new_status
        db.add(history)

    try:
        db.commit()
    except Exception:
        db.rollback()
        raise

    return db.scalar(
        select(Complaint)
        .options(selectinload(Complaint.status_history))
        .where(Complaint.id == complaint_id)
    )
