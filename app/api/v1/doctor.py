from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_active_user
from app.auth.permissions import require_admin
from app.db.session import get_db

from app.models.user import User

from app.schemas.doctor import (
    DoctorCreate,
    DoctorUpdate,
    DoctorResponse,
)

from app.services.doctor_service import DoctorService


router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"],
)

# Create Doctor only admin
@router.post(
    "",
    response_model=DoctorResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_doctor(
    doctor_data: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    doctor_service = DoctorService(db)

    return doctor_service.create_doctor(
        doctor_data
    )
    
    
# Get All Doctors
# Any authenticated user can view doctors.
@router.get(
    "",
    response_model=list[DoctorResponse],
)
def get_doctors(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    doctor_service = DoctorService(db)

    return doctor_service.get_doctors()


# Get Doctor By ID
@router.get(
    "/{doctor_id}",
    response_model=DoctorResponse,
)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    doctor_service = DoctorService(db)

    return doctor_service.get_doctor(
        doctor_id
    )
    

# Update Doctor Only Admin.
@router.put(
    "/{doctor_id}",
    response_model=DoctorResponse,
)
def update_doctor(
    doctor_id: int,
    doctor_data: DoctorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    doctor_service = DoctorService(db)

    return doctor_service.update_doctor(
        doctor_id,
        doctor_data,
    )
    
    
# Delete Doctor Only Admin.
@router.delete(
    "/{doctor_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    doctor_service = DoctorService(db)

    doctor_service.delete_doctor(
        doctor_id
    )