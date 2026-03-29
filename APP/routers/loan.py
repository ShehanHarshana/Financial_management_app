from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/loans",
    tags=['Loans']
)


@router.post("/", response_model=schemas.loan.LoanResponse)
def create_loan(loan: schemas.loan.LoanCreate, db: Session = Depends(get_db)):

    new_loan = models.Loan(**loan.model_dump())

    if loan.date:
        new_loan.date = loan.date



    total_interest = (loan.loan_amount * (loan.annual_interest_rate / 100)) * loan.duration_years
    total_payable = loan.loan_amount + total_interest
    total_months = loan.duration_years * 12

    new_loan.monthly_installment = total_payable / total_months
    new_loan.monthly_interest = total_interest / total_months


    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)

    return new_loan


@router.delete("/{loan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_loan(loan_id: int, db: Session = Depends(get_db)):

    loan = db.query(models.Loan).filter(models.Loan.loan_id == loan_id).first()


    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan with id {loan_id} not found"
        )


    try:
        db.delete(loan)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    return None