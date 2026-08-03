from sqlalchemy.orm import Session

from app.models.doctors import Doctor
from app.core.enums import UserRole

from app.repositories.doctor_repository import DoctorRepository
from app.repositories.user_repository import UserRepository
from app.repositories.department_repository import DepartmentRepository

from app.schemas.doctor import DoctorCreate, DoctorUpdate

from app.exceptions.doctor import (
    DoctorAlreadyExistsException,
    DoctorLicenseAlreadyExistsException,
    DoctorNotFoundException,
    InvalidDoctorUserException,
)

from app.exceptions.department import DepartmentNotFoundException


class DoctorService:

    def __init__(self, db: Session):
        self.doctor_repository = DoctorRepository(db)
        self.user_repository = UserRepository(db)
        self.department_repository = DepartmentRepository(db)

    def create_doctor(
        self,
        doctor_data: DoctorCreate,
    ) -> Doctor:

        user = self.user_repository.get_by_id(
            doctor_data.user_id
        )

        if user is None:
            raise InvalidDoctorUserException()

        if user.role != UserRole.DOCTOR:
            raise InvalidDoctorUserException()

        if self.doctor_repository.get_by_user_id(user.id):
            raise DoctorAlreadyExistsException()

        department = self.department_repository.get_by_id(
            doctor_data.department_id
        )

        if department is None:
            raise DepartmentNotFoundException()

        if self.doctor_repository.get_by_license_number(
            doctor_data.license_number
        ):
            raise DoctorLicenseAlreadyExistsException()

        doctor = Doctor(
            user_id=doctor_data.user_id,
            department_id=doctor_data.department_id,
            specialization=doctor_data.specialization,
            license_number=doctor_data.license_number,
            experience_years=doctor_data.experience_years,
            consultation_fee=doctor_data.consultation_fee,
        )

        return self.doctor_repository.create(doctor)

    def get_doctor(
        self,
        doctor_id: int,
    ) -> Doctor:

        doctor = self.doctor_repository.get_by_id(
            doctor_id
        )

        if doctor is None:
            raise DoctorNotFoundException()

        return doctor

    def get_doctors(self) -> list[Doctor]:
        return self.doctor_repository.get_all()

    def update_doctor(
        self,
        doctor_id: int,
        doctor_data: DoctorUpdate,
    ) -> Doctor:

        doctor = self.get_doctor(doctor_id)

        if doctor_data.department_id is not None:
            department = self.department_repository.get_by_id(
                doctor_data.department_id
            )

            if department is None:
                raise DepartmentNotFoundException()

        if doctor_data.license_number is not None:
            existing_doctor = (
                self.doctor_repository.get_by_license_number(
                    doctor_data.license_number
                )
            )

            if (
                existing_doctor
                and existing_doctor.id != doctor.id
            ):
                raise DoctorLicenseAlreadyExistsException()

        update_data = doctor_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(doctor, field, value)

        return self.doctor_repository.update(
            doctor
        )

    def delete_doctor(
        self,
        doctor_id: int,
    ):

        doctor = self.get_doctor(
            doctor_id
        )

        self.doctor_repository.delete(
            doctor
        )