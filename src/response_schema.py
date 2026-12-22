import re
from typing import Literal
from pydantic import BaseModel, Field, field_validator, model_validator


class InternAssistantResponse(BaseModel):
    status: Literal["answered", "insufficient_information"]

    answer: str = Field(min_length=1)

    source_id: str | None = None

    page: int | None = Field(default=None, ge=1)

    message: str = Field(min_length=1)

    @field_validator("source_id")
    @classmethod
    def validate_source_id(cls, value):
        if value is not None and not re.fullmatch(r"GLI_\d{3}", value):
            raise ValueError("Invalid source ID format.")
        return value

    @model_validator(mode="after")
    def validate_citation(self):
        if self.status == "answered":
            if self.source_id is None or self.page is None:
                raise ValueError(
                    "Answered responses require a source ID and page."
                )

        if self.status == "insufficient_information":
            if self.source_id is not None or self.page is not None:
                raise ValueError(
                    "Insufficient-information responses must not include citations."
                )

        return self
