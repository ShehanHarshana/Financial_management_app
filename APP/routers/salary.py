from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import extract
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/salaries",
    tags=['Salaries']
)


@router.post("/", response_model=schemas.salary.SalaryResponse)
def create_salary(salary: schemas.salary.SalaryCreate, db: Session = Depends(get_db)):

    employee = db.query(models.Employee).filter(models.Employee.employee_id == salary.employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")


    attendance_records = db.query(models.Attendance).filter(
        models.Attendance.employee_id == salary.employee_id,
        extract('month', models.Attendance.date) == salary.month.month,
        extract('year', models.Attendance.date) == salary.month.year
    ).all()

    total_hours = sum(rec.total_hours_worked for rec in attendance_records)


    hourly_rate = (employee.basic_salary / employee.standerd_working_days_per_month) / employee.standerd_working_hours_per_day
    calculated_total = (total_hours * hourly_rate) + salary.allowances


    new_salary = models.Salary(**salary.model_dump())
    db.add(new_salary)
    db.commit()
    db.refresh(new_salary)


    new_salary.total_salary = round(calculated_total, 2)

    return new_salary