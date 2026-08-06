from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.core.enums import UserRole

from app.repositories.patient_repository import PatientRepository
from app.repositories.user_repository import UserRepository

from app.schemas.patient import (
    PatientCreate,
    PatientUpdate,
)

from app.exceptions.patient import (
    PatientAlreadyExistsException,
    PatientNotFoundException,
    InvalidPatientUserException,
)


class PatientService:
    
    def __init__(self, db: Session):
        self.patient_repository = PatientRepository(db)
        self.user_repository = UserRepository(db)
        
    def create_patient(
            self,
            patient_data: PatientCreate,
        ) -> Patient:

            user = self.user_repository.get_by_id(
                patient_data.user_id
            )

            if user is None:
                raise InvalidPatientUserException()

            if user.role != UserRole.PATIENT:
                raise InvalidPatientUserException()

            if self.patient_repository.get_by_user_id(
                user.id
            ):
                raise PatientAlreadyExistsException()

            patient = Patient(
                user_id=patient_data.user_id,
                date_of_birth=patient_data.date_of_birth,
                gender=patient_data.gender,
                blood_group=patient_data.blood_group,
                height_cm=patient_data.height_cm,
                weight_kg=patient_data.weight_kg,
                address=patient_data.address,
                emergency_contact_name=patient_data.emergency_contact_name,
                emergency_contact_phone=patient_data.emergency_contact_phone,
            )

            return self.patient_repository.create(patient)
        
    def get_patient(
            self,
            patient_id: int,
        ) -> Patient:

            patient = self.patient_repository.get_by_id(
                patient_id
            )

            if patient is None:
                raise PatientNotFoundException()

            return patient
        
    def get_patients(self):
            return self.patient_repository.get_all()

    def update_patient(
            self,
            patient_id: int,
            patient_data: PatientUpdate,
        ) -> Patient:

            patient = self.get_patient(
                patient_id
            )

            update_data = patient_data.model_dump(
                exclude_unset=True
            )

            for field, value in update_data.items():
                setattr(patient, field, value)

            return self.patient_repository.update(
                patient
            )

    def delete_patient(
            self,
            patient_id: int,
        ):

            patient = self.get_patient(
                patient_id
            )

            self.patient_repository.delete(
                patient
            )