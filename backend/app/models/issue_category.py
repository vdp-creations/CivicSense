from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base


class IssueCategory(Base):
    __tablename__ = "issue_categories"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True
    )

    description: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    complaints = relationship(
        "Complaint",
        back_populates="category",
    )

    predictions = relationship(
        "MLPrediction",
        back_populates="predicted_category",
    )