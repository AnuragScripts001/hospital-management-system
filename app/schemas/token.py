from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from app.core.enums import UserRole


class Token(BaseModel):
    access_token: str
    token_type: str
    
    
class TokenPayload(BaseModel):
    sub: str
    role: UserRole
    exp: int
    
class TokenResponse(BaseModel):
    access_token: str
    token_type: str