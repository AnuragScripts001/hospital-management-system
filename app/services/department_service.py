from sqlalchemy.orm import Session

from app.models.department import Department
from app.repositories.department_repository import DepartmentRepository
from app.schemas.department import (
                    DepartmentCreate,
                    DepartmentUpdate,
                )
from app.exceptions.department import (
    DepartmentAlreadyExistsException,
    DepartmentNotFoundException,
)

class DepartmentService:
    def __init__(self, db: Session):
        self.department_repository = DepartmentRepository(db)
        
        
    def create_department(
        self,
        department_data: DepartmentCreate,
    ) -> Department:

        existing_department = (
            self.department_repository.get_by_name(
                department_data.name
            )
        )

        if existing_department:
            raise DepartmentAlreadyExistsException()

        department = Department(
            name=department_data.name,
            description=department_data.description,
        )

        return self.department_repository.create(department)
    
    def get_department(
        self,
        department_id: int,
    ) -> Department:

        department = self.department_repository.get_by_id(
            department_id
        )

        if department is None:
            raise DepartmentNotFoundException()

        return department

    def get_departments(self):
        return self.department_repository.get_all()
    
    
    def update_department(
        self,
        department_id: int,
        department_data: DepartmentUpdate,
    ) -> Department:

        department = self.get_department(department_id)

        update_data = department_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(department, field, value)

        return self.department_repository.update(
            department
        )

    def delete_department(
        self,
        department_id: int,
    ):

        department = self.get_department(department_id)

        self.department_repository.delete(department)
    
