from typing import Literal

from pydantic import BaseModel, Field, field_validator


class ComplaintStatusUpdate(BaseModel):
    status: Literal[
        "under_review",
        "in_progress",
        "resolved",
        "rejected",
    ]

    remarks: str | None = Field(
        default=None,
        max_length=1000,
    )

    @field_validator("remarks")
    @classmethod
    def clean_remarks(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        return value or None