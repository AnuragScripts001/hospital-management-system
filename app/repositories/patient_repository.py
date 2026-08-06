from sqlalchemy.orm import Session
from app.models.patient import Patient

class PatientRepository:
    def __init__(self, db: Session):
        self.db = db
        
    def create(self, patient: Patient) -> Patient:
        self.db.add(patient)
        self.db.commit()
        self.db.refresh(patient)
        return patient
    
    def get_by_id(self, patient_id: int) -> Patient | None:
        return (
            self.db.query(Patient)
            .filter(Patient.id == patient_id)
            .first()
        )
        
    def get_by_user_id(self, user_id: int) -> Patient | None:
        return (
            self.db.query(Patient)
            .filter(Patient.user_id == user_id)
            .first()
        )
        
    def get_all(self) -> list[Patient]:
        return (
            self.db.query(Patient)
            .order_by(Patient.id)
            .all()
        )

    def update(self, patient: Patient) -> Patient:
        self.db.commit()
        self.db.refresh(patient)
        return patient

    def delete(self, patient: Patient) -> None:
        self.db.delete(patient)
        self.db.commit()
    