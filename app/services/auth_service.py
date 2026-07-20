from sqlalchemy.orm import Session

from app.auth.hashing import hash_password
from app.core.enums import UserRole
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.exceptions.auth import EmailAlreadyExistsException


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
            email=user_data.email, password_hash=hashed_password, 
            phone=user_data.phone, role=UserRole.PATIENT, 
        ) 
        return self.user_repository.create(user)