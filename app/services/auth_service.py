from sqlalchemy.orm import Session

from app.auth.hashing import hash_password
from app.core.enums import UserRole
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserLogin
from app.schemas.token import TokenResponse
from app.exceptions.auth import EmailAlreadyExistsException, InvalidCredentialsException, UserInactiveException
from app.auth.hashing import verify_password
from app.auth.jwt import create_access_token


class AuthService: 
    def __init__(self, db: Session): 
        self.user_repository = UserRepository(db) 
    
    def register_user(self, user_data: UserCreate) -> User: 
        existing_user = self.user_repository.get_by_email(
            user_data.email 
        )
         
        if existing_user: 
            raise EmailAlreadyExistsException()
        
        
        hashed_password = hash_password( 
            user_data.password 
        ) 
        
        
        user = User( 
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            password_hash=hashed_password,
            phone=user_data.phone,
            role=UserRole.PATIENT,
            is_active=True,
            is_verified=True,   # Development only
            # TODO: Change to False when email verification is implemented.
        ) 
        return self.user_repository.create(user)
    
    
    def login_user(self, login_data: UserLogin):
        # Step 1: Find user by email
        user = self.user_repository.get_by_email(login_data.email)

        # Step 2: User not found
        if user is None:
            raise InvalidCredentialsException()

        # Step 3: Verify password
        if not verify_password(
            login_data.password,
            user.password_hash,
        ):
            raise InvalidCredentialsException()

        # Step 4: Check if account is active
        if not user.is_active:
            raise UserInactiveException()

        # Step 5: Check if account is verified
        if not user.is_verified:
            raise InvalidCredentialsException()

        # Step 6: Generate JWT
        access_token = create_access_token(
            data={
                "sub": str(user.id),
                "role": user.role.value,
            }
        )

        # Step 7: Return response
        return TokenResponse(
        access_token=access_token,
        token_type="bearer",
    )
        