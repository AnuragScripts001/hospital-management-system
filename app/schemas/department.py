from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class DepartmentCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100,
    )
    
    description: str | None = Field(
        default=None,
        max_length=1000,
    )
    
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )
    
    
class DepartmentUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=1000,
    )

    is_active: bool | None = None

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class DepartmentResponse(BaseModel):
    id: int

    name: str

    description: str | None

    is_active: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )