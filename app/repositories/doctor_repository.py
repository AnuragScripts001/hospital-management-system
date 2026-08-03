from sqlalchemy.orm import Session
from app.models.doctors import Doctor


class DoctorRepository:
    def __init__(self,db: Session):
        self.db = db
        
    def create(self, doctor: Doctor):
        self.db.add(doctor)
        self.db.commit()
        self.db.refresh(doctor)
        return doctor
    
    def get_by_id(self, doctor_id: int) -> Doctor | None:
        return (
            self.db.query(Doctor)
            .filter(Doctor.id == doctor_id)
            .first()
        )
        
    def get_by_user_id(self, user_id: int) -> Doctor | None:
        return (
            self.db.query(Doctor)
            .filter(Doctor.user_id == user_id)
            .first()
        )
        
    def get_by_license_number(
            self,
            license_number: str,
        ) -> Doctor | None:
        return (
            self.db.query(Doctor)
            .filter(
                Doctor.license_number == license_number
            )
            .first()
        )
        
    def get_all(self) -> list[Doctor]:
        return (
            self.db.query(Doctor)
            .order_by(Doctor.id)
            .all()
        )

    def update(self, doctor: Doctor) -> Doctor:
        self.db.commit()
        self.db.refresh(doctor)
        return doctor

    def delete(self, doctor: Doctor) -> None:
        self.db.delete(doctor)
        self.db.commit()