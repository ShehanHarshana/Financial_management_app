from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/expenses",
    tags=['Expenses']
)


@router.post("/", response_model=schemas.expenses.ExpenseResponse, status_code=status.HTTP_201_CREATED)
def create_expense(expense: schemas.expenses.ExpenseCreate, db: Session = Depends(get_db)):

    current_owner_id = 1


    expense_data = expense.model_dump()
    expense_data["owner_id"] = current_owner_id

    new_expense = models.Expenses(**expense_data)
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense


@router.get("/", response_model=List[schemas.expenses.ExpenseResponse])
def get_expenses(db: Session = Depends(get_db)):

    return db.query(models.expenses).all()