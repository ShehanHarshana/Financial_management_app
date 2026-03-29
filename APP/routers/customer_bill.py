from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/bill",
    tags=['Customer Bills']
)


@router.post("/", response_model=schemas.customer_bill.CustomerBillResponse, status_code=status.HTTP_201_CREATED)
def create_bill(bill: schemas.customer_bill.CustomerBillCreate, db: Session = Depends(get_db)):

    current_owner_id = 1

    customer = db.query(models.Customer).filter(models.Customer.customer_id == bill.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    bill_data = bill.model_dump()
    bill_data["owner_id"] = current_owner_id

    new_bill = models.customer_bill.CustomerBill(**bill_data)

    try:
        db.add(new_bill)
        db.commit()
        db.refresh(new_bill)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database Error: {str(e)}")

    return new_bill

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bill(id: int, db: Session = Depends(get_db)):

    bill_query = db.query(models.CustomerBill).filter(models.CustomerBill.bill_id == id)
    bill = bill_query.first()


    if bill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Bill with id: {id} does not exist"
        )


    bill_query.delete(synchronize_session=False)
    db.commit()


    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=schemas.customer_bill.CustomerBillResponse)
def update_bill_status(id: int, bill_update: schemas.customer_bill.CustomerBillUpdate, db: Session = Depends(get_db)):

    bill_query = db.query(models.CustomerBill).filter(models.CustomerBill.bill_id == id)
    bill = bill_query.first()


    if not bill:
        raise HTTPException(status_code=404, detail=f"Bill with id {id} not found")


    update_data = bill_update.model_dump(exclude_unset=True)


    if "paid_advance_amount" in update_data:

        new_total_advance = bill.paid_advance_amount + update_data["paid_advance_amount"]
        update_data["paid_advance_amount"] = new_total_advance


    bill_query.update(update_data, synchronize_session=False)

    db.commit()
    db.refresh(bill)

    return bill