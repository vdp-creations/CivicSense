from datetime import datetime

from sqlalchemy import Enum, Integer, String, func
from sqlalchemy.dialects.mysql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150), nullable=False, unique=True
    )

    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    role: Mapped[str] = mapped_column(
        Enum("citizen", "admin", name="user_role"),
        nullable=False,
        server_default="citizen",
    )

    created_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP,
        nullable=True,
        server_default=func.current_timestamp(),
    )

    complaints = relationship(
        "Complaint",
        back_populates="user",
    )

    status_changes = relationship(
        "ComplaintStatusHistory",
        back_populates="changed_by_user",
    )