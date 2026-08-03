from decimal import Decimal
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field



class DoctorCreate(BaseModel):
    user_id: int

    department_id: int

    specialization: str = Field(
        min_length=2,
        max_length=255,
    )
    license_number: str = Field(
        min_length=2,
        max_length=100,
    )
    experience_years: int = Field(
        ge=0,
    )
    consultation_fee: Decimal = Field(
        gt=0,
    )
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )
    
    
    
class DoctorUpdate(BaseModel):
    department_id: int | None = None
    specialization: str | None = Field(
        default=None,
        min_length=2,
        max_length=255,
    )
    license_number: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )
    experience_years: int | None = Field(
        default=None,
        ge=0,
    )
    consultation_fee: Decimal | None = Field(
        default=None,
        gt=0,
    )
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class DoctorResponse(BaseModel):
    id: int
    user_id: int
    department_id: int
    specialization: str
    license_number: str
    experience_years: int
    consultation_fee: Decimal
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )