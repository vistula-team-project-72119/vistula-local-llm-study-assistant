"""Validated API and model response schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SummaryRequest(BaseModel):
    text: str = Field(min_length=30, max_length=20000, description="Study material to summarize")

    @field_validator("text")
    @classmethod
    def text_must_contain_non_whitespace(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 30:
            raise ValueError("Please enter at least 30 non-whitespace characters.")
        return value


class GeneratedSummary(BaseModel):
    """The strict structure expected from the model."""

    summary: str = Field(min_length=20, max_length=3000)
    key_points: list[str] = Field(min_length=3, max_length=8)

    @field_validator("key_points")
    @classmethod
    def points_must_be_nonempty(cls, value: list[str]) -> list[str]:
        cleaned = [point.strip() for point in value]
        if any(not point for point in cleaned):
            raise ValueError("Key points cannot be empty.")
        return cleaned


class SummaryResponse(GeneratedSummary):
    id: int
    model: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SummaryListResponse(BaseModel):
    items: list[SummaryResponse]
    limit: int
