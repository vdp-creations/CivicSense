from datetime import datetime

from sqlalchemy import (
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.mysql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.schema import FetchedValue

from backend.app.models.base import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    category_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("issue_categories.id"),
        nullable=True,
    )

    title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    location: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    priority: Mapped[str | None] = mapped_column(
        Enum("low", "medium", "high", "critical"),
        nullable=True,
        server_default="medium",
    )

    status: Mapped[str | None] = mapped_column(
        Enum(
            "submitted",
            "under_review",
            "in_progress",
            "resolved",
            "rejected",
        ),
        nullable=True,
        server_default="submitted",
    )

    created_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP,
        nullable=True,
        server_default=func.current_timestamp(),
    )

    updated_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP,
        nullable=True,
        server_default=func.current_timestamp(),
        server_onupdate=FetchedValue(),
    )

    user = relationship(
        "User",
        back_populates="complaints",
    )

    category = relationship(
        "IssueCategory",
        back_populates="complaints",
    )

    status_history = relationship(
        "ComplaintStatusHistory",
        back_populates="complaint",
    )

    ml_predictions = relationship(
        "MLPrediction",
        back_populates="complaint",
    )