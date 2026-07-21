from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.auth.jwt import decode_access_token
from app.repositories.user_repository import UserRepository
from app.exceptions.auth import InvalidTokenException, UserInactiveException
from app.models.user import User
from app.schemas.token import TokenResponse, TokenPayload

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/token"
)


async def get_current_payload(
    token: str = Depends(oauth2_scheme),
):
    try:
        return decode_access_token(token)

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
        

def get_current_user(
    payload: TokenPayload = Depends(get_current_payload),
    db: Session = Depends(get_db),
) -> User:

    repository = UserRepository(db)

    user = repository.get_by_id(int(payload.sub))

    if user is None:
        raise InvalidTokenException()

    return user



def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:

    if not current_user.is_active:
        raise UserInactiveException()

    return current_user