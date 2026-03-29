from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/attendance",
    tags=['Attendance']
)


@router.post("/", response_model=schemas.attendance.AttendanceResponse, status_code=status.HTTP_201_CREATED)
def mark_attendance(attendance: schemas.attendance.AttendanceCreate, db: Session = Depends(get_db)):

    employee = db.query(models.Employee).filter(models.Employee.employee_id == attendance.employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")


    new_attendance = models.Attendance(**attendance.model_dump())
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return new_attendance


@router.get("/employee/{employee_id}", response_model=List[schemas.attendance.AttendanceResponse])
def get_employee_attendance(employee_id: int, db: Session = Depends(get_db)):

    attendance_records = db.query(models.Attendance).filter(models.Attendance.employee_id == employee_id).all()
    return attendance_records