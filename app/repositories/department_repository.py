from sqlalchemy.orm import Session
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentResponse, DepartmentUpdate

class DepartmentRepository:
    def __init__(self, db: Session):
        self.db = db
        
        
    def create(self, department: Department) -> Department:
        self.db.add(department)
        self.db.commit()
        self.db.refresh(department)
        return department
    
    
    def get_by_id(self, department_id: int) -> Department | None:
        return (
            self.db.query(Department)
            .filter(Department.id == department_id)
            .first()
        )
        
        
    def get_by_name(self, name: str) -> Department | None:
        return (
            self.db.query(Department)
            .filter(Department.name == name)
            .first()
        )
        
        
    def get_all(self) -> list[Department]:
        return (
            self.db.query(Department)
            .order_by(Department.name)
            .all()
        )
        
        
    def update(self, department: Department) -> Department:
        self.db.commit()
        self.db.refresh(department)
        return department
    
    
    def delete(self, department: Department) -> None:
        self.db.delete(department)
        self.db.commit()