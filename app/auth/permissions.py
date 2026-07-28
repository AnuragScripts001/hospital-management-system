from fastapi import Depends
from app.auth.dependencies import get_current_active_user
from app.core.enums import UserRole
from app.exceptions.auth import PermissionDeniedException
from app.models.user import User

def require_roles(*allowed_roles: UserRole):
    def role_checker(
            current_user: User = Depends(get_current_active_user)
        ) -> User:
        if current_user.role not in allowed_roles:
            raise PermissionDeniedException
        
        return current_user
    
    return role_checker


require_admin = require_roles(UserRole.ADMIN)
require_doctor = require_roles(UserRole.DOCTOR)
require_patient = require_roles(UserRole.PATIENT)
require_receptionist = require_roles(UserRole.RECEPTIONIST)
require_nurse = require_roles(UserRole.NURSE)
require_lab_technician = require_roles(UserRole.LAB_TECHNICIAN)
require_pharmacist = require_roles(UserRole.PHARMACIST)
    


# def require_admin(
#     current_user: User = Depends(get_current_active_user),
# ) -> User:

#     if current_user.role != UserRole.ADMIN:
#         raise PermissionDeniedException()

#     return current_user


# def require_doctor(
#     current_user: User = Depends(get_current_active_user),
# ) -> User:

#     if current_user.role != UserRole.DOCTOR:
#         raise PermissionDeniedException()

#     return current_user


# def require_patient(
#     current_user: User = Depends(get_current_active_user),
# ) -> User:

#     if current_user.role != UserRole.PATIENT:
#         raise PermissionDeniedException()

#     return current_user



# def require_receptionist(
#     current_user: User = Depends(get_current_active_user),
# ) -> User:

#     if current_user.role != UserRole.RECEPTIONIST:
#         raise PermissionDeniedException()

#     return current_user



