
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ComplaintCreate(BaseModel):
    category_id: int | None = None

    title: str = Field(min_length=5, max_length=200)

    description: str = Field(min_length=10)

    location: str = Field(min_length=3, max_length=255)

    @field_validator("title", "description", "location")
    @classmethod
    def clean_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty.")

        return value


class ComplaintStatusHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    old_status: str | None
    new_status: str
    remarks: str | None
    changed_at: datetime | None


class ComplaintResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    category_id: int | None
    title: str
    description: str
    location: str
    priority: str | None
    status: str | None
    created_at: datetime | None
    updated_at: datetime | None
    status_history: list[ComplaintStatusHistoryResponse] = Field(
        default_factory=list
    )
