from typing import Literal
from pydantic import BaseModel, Field, field_validator, ConfigDict

class IncidentCreate(BaseModel):
    service: str = Field(min_length=3, max_length=100)
    error_code: int = Field(ge=400, le=599)
    message: str = Field(min_length=10, max_length=1000)
    severity: Literal["low", "medium", "high", "critical"]

    @field_validator("service", mode="before")
    @classmethod
    def clean_service(cls, value):
        if isinstance(value, str):
            return value.strip()

        return value


class IncidentUpdate(BaseModel):
    severity: Literal["low", "medium", "high", "critical"] | None = None


class IncidentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    service: str
    error_code: int
    message: str
    severity: Literal["low", "medium", "high", "critical"]
