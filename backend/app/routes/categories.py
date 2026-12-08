from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.models import IssueCategory
from backend.app.schemas.issue_category import IssueCategoryResponse


router = APIRouter(tags=["Categories"])


@router.get(
    "/categories",
    response_model=list[IssueCategoryResponse],
)
def get_categories(db: Session = Depends(get_db)):
    statement = select(IssueCategory).order_by(IssueCategory.id)
    categories = db.scalars(statement).all()
    return categories