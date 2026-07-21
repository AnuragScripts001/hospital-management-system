from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from app.core.enums import UserRole



class UserCreate(BaseModel):
    """Schema used to register a new user."""
    first_name: str = Field(
        min_length=2,
        max_length=100,
    )

    last_name: str = Field(
        min_length=2,
        max_length=100,
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128,
    )

    phone: str = Field(
        min_length=10,
        max_length=20,
        pattern=r"^\+?[1-9]\d{9,14}$",
    )
    

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )
    
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
    
class UserResponse(BaseModel):
    id: int

    first_name: str

    last_name: str

    email: EmailStr

    phone: str

    role: UserRole

    is_active: bool

    is_verified: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
    

class Token(BaseModel):
    access_token: str
    token_type: str
    
    
class TokenPayload(BaseModel):
    sub: str
    role: UserRole
    exp: int
    
class LoginResponse:
    access_token = str
    token_type = str