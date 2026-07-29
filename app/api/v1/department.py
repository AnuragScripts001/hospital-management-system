from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.models.department import Department
from app.auth.dependencies import get_current_active_user
from app.auth.permissions import require_admin
from app.db.session import get_db
from app.models.user import User
from app.schemas.department import (
        DepartmentCreate,
        DepartmentUpdate,
        DepartmentResponse,
    )
from app.services.department_service import DepartmentService


router = APIRouter(
    prefix="/departments",
    tags=["Departments"],
)



# Create Department
@router.post(
    "",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_department(
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    department_service = DepartmentService(db)
    return department_service.create_department(department_data)




# Get All Departments
@router.get(
    "",
    response_model=list[DepartmentResponse],
)
def get_departments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    department_service = DepartmentService(db)
    return department_service.get_departments()



# Get Department By ID
@router.get(
    "/{department_id}",
    response_model=DepartmentResponse,
)
def get_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    department_service = DepartmentService(db)
    return department_service.get_department(department_id)


# Update Department
@router.put(
    "/{department_id}",
    response_model=DepartmentResponse,
)
def update_department(
    department_id: int,
    department_data: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    department_service = DepartmentService(db)
    return department_service.update_department(
        department_id,
        department_data,
    )
    

# Delete Department
@router.delete(
    "/{department_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    department_service = DepartmentService(db)
    department_service.delete_department(department_id)