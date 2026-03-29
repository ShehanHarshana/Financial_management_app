from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/customers",
    tags=['Customers']
)


@router.post("/", response_model=schemas.customer.CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(customer: schemas.customer.CustomerCreate, db: Session = Depends(get_db)):

    current_owner_id = 1

    customer_data = customer.model_dump()
    customer_data["owner_id"] = current_owner_id

    new_customer = models.Customer(**customer.model_dump())

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


@router.get("/{id}", response_model=schemas.customer.CustomerResponse)
def get_customer(id: int, db: Session = Depends(get_db)):
    customer = db.query(models.Customer).filter(models.Customer.customer_id == id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer