from datetime import date, datetime
from decimal import Decimal

from pydantic import (
    BaseModel, 
    ConfigDict, 
    Field,
)
from app.core.enums import (
    Gender,
    BloodGroup,
)

class PatientCreate(BaseModel):
    user_id: int 
    date_of_birth: date 
    gender: Gender
    blood_group: BloodGroup 
    height_cm: Decimal = Field(
        gt=0,
    )
    weight_kg: Decimal = Field(
        gt=0,
    )
    address: str = Field(
        min_length=5,
        max_length=500,
    )
    emergency_contact_name: str = Field(
        min_length=2,
        max_length=100,
    )
    emergency_contact_phone: str = Field(
        min_length=10,
        max_length=20,
        pattern=r"^\+?[1-9]\d{9,14}$",
    )
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class PatientUpdate(BaseModel):
    date_of_birth: date | None = None
    gender: Gender | None = None
    blood_group: BloodGroup | None = None
    height_cm: Decimal | None = Field(
        default=None,
        gt=0,
    )
    weight_kg: Decimal | None = Field(
        default=None,
        gt=0,
    )
    address: str | None = Field(
        default=None,
        min_length=5,
        max_length=500,
    )
    emergency_contact_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )
    emergency_contact_phone: str | None = Field(
        default=None,
        min_length=10,
        max_length=20,
        pattern=r"^\+?[1-9]\d{9,14}$",
    )
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )
    

class PatientResponse(BaseModel):
    id: int
    user_id: int
    date_of_birth: date
    gender: Gender
    blood_group: BloodGroup
    height_cm: Decimal
    weight_kg: Decimal
    address: str
    emergency_contact_name: str
    emergency_contact_phone: str
    created_at: datetime
    model_config = ConfigDict(
        from_attributes=True,
    )
    