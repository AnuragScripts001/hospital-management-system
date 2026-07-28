from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.schemas.token import Token, TokenResponse
from app.services.auth_service import AuthService
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.auth.permissions import require_admin, require_doctor

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)
    return auth_service.register_user(user_data)


@router.post(
    "/login",
    response_model=Token,
    status_code=status.HTTP_200_OK,
)
def login(
    login_data: UserLogin,
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)
    return auth_service.login_user(login_data)


@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(
    current_user: User = Depends(get_current_active_user),
):
    return current_user

@router.get("/admin/dashboard")
def admin_dashboard(
    current_user: User = Depends(require_admin),
):
    return {
        "message": "Welcome Admin",
        "user": current_user.email,
    }
    
@router.get("/doctor/dashboard")
def doctor_dashboard(
    current_user: User = Depends(require_doctor),
):
    return {
        "message": "Welcome Doctor",
        "user": current_user.email,
    }

@router.post("/token", response_model=TokenResponse)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)

    login_data = UserLogin(
        email=form_data.username,
        password=form_data.password,
    )

    return auth_service.login_user(login_data)