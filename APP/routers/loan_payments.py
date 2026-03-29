from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/loan-payments",
    tags=['Loan Payments']
)


@router.post("/", response_model=schemas.loan_payment.LoanPaymentResponse)
def create_loan_payment(payment: schemas.loan_payment.LoanPaymentCreate, db: Session = Depends(get_db)):

    loan = db.query(models.Loan).filter(models.Loan.loan_id == payment.loan_id).first()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")


    new_payment = models.LoanPayment(**payment.model_dump())
    db.add(new_payment)


    interest_expense = models.Expenses(
        category="Loan Interest",
        amount=loan.monthly_interest,
        date=date.today(),
        owner_id=payment.owner_id
    )
    db.add(interest_expense)

    db.commit()
    db.refresh(new_payment)
    return new_payment


@router.get("/loan/{loan_id}", response_model=List[schemas.loan_payment.LoanPaymentResponse])
def get_payments_for_loan(loan_id: int, db: Session = Depends(get_db)):

    payments = db.query(models.LoanPayment).filter(models.LoanPayment.loan_id == loan_id).all()
    return payments