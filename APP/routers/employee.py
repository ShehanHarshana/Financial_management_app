from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/employees",
    tags=['Employees']
)


@router.post("/", response_model=schemas.employee.EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: schemas.employee.EmployeeCreate, db: Session = Depends(get_db)):

    current_owner_id = 1


    db_employee = db.query(models.Employee).filter(models.Employee.g_mail == employee.g_mail).first()
    if db_employee:
        raise HTTPException(status_code=400, detail="Email already registered")


    employee_data = employee.model_dump()
    employee_data["owner_id"] = current_owner_id

    new_employee = models.Employee(**employee_data)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


@router.get("/", response_model=List[schemas.employee.EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):

    employees = db.query(models.Employee).all()
    return employees