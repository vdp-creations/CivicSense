from datetime import datetime

from sqlalchemy import ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.mysql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base


class ComplaintStatusHistory(Base):
    __tablename__ = "complaint_status_history"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    complaint_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("complaints.id"),
        nullable=False,
    )

    changed_by: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    old_status: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )

    new_status: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    remarks: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    changed_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP,
        nullable=True,
        server_default=func.current_timestamp(),
    )

    complaint = relationship(
        "Complaint",
        back_populates="status_history",
    )

    changed_by_user = relationship(
        "User",
        back_populates="status_changes",
    )