from datetime import datetime
from decimal import Decimal

from sqlalchemy import Enum, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.dialects.mysql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base


class MLPrediction(Base):
    __tablename__ = "ml_predictions"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    complaint_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("complaints.id"),
        nullable=False,
    )

    predicted_category_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("issue_categories.id"),
        nullable=True,
    )

    predicted_priority: Mapped[str | None] = mapped_column(
        Enum(
            "low",
            "medium",
            "high",
            "critical",
            name="prediction_priority",
        ),
        nullable=True,
    )

    confidence_score: Mapped[Decimal | None] = mapped_column(
        Numeric(6, 5),
        nullable=True,
    )

    model_version: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    predicted_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP,
        nullable=True,
        server_default=func.current_timestamp(),
    )

    complaint = relationship(
        "Complaint",
        back_populates="ml_predictions",
    )

    predicted_category = relationship(
        "IssueCategory",
        back_populates="predictions",
    )