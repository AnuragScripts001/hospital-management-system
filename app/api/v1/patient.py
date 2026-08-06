from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.auth.dependencies import get_current_active_user
from app.auth.permissions import require_admin

from app.models.user import User

from app.schemas.patient import (
    PatientCreate,
    PatientUpdate,
    PatientResponse,
)

from app.services.patient_service import PatientService


router = APIRouter(
    prefix="/patients",
    tags=["Patients"],
)


@router.post(
    "",
    response_model=PatientResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_patient(
    patient_data: PatientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    patient_service = PatientService(db)

    return patient_service.create_patient(
        patient_data
    )
    
    
#get all patients
@router.get(
    "",
    response_model=list[PatientResponse],
)
def get_patients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    patient_service = PatientService(db)

    return patient_service.get_patients()


#get patient
@router.get(
    "/{patient_id}",
    response_model=PatientResponse,
)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    patient_service = PatientService(db)

    return patient_service.get_patient(
        patient_id
    )
    

# Upadate patient
@router.put(
    "/{patient_id}",
    response_model=PatientResponse,
)
def update_patient(
    patient_id: int,
    patient_data: PatientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    patient_service = PatientService(db)

    return patient_service.update_patient(
        patient_id,
        patient_data,
    )
    
#delete patient
@router.delete(
    "/{patient_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    patient_service = PatientService(db)

    patient_service.delete_patient(
        patient_id
    )
    
