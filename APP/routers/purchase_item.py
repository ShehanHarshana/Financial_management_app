from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.database import get_db
from .. import models, schemas
from datetime import date

router = APIRouter(
    prefix="/purchase-items",
    tags=['Purchasing item']
)



@router.post("/", response_model=schemas.purchase_item.PurchaseItemResponse, status_code=status.HTTP_201_CREATED)
def create_purchase_item(item: schemas.purchase_item.PurchaseItemCreate, db: Session = Depends(get_db)):

    current_owner_id = 1


    item_data = item.model_dump()
    item_data["owner_id"] = current_owner_id
    if not item_data["date"]:
        item_data["date"] = date.today()

    new_item = models.PurchaseItem(**item_data)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item



@router.get("/", response_model=List[schemas.purchase_item.PurchaseItemResponse])
def get_purchase_items(db: Session = Depends(get_db)):

    return db.query(models.PurchaseItem).all()



@router.put("/{item_id}", response_model=schemas.purchase_item.PurchaseItemResponse)
def update_purchase_item(item_id: int, updated_item: schemas.purchase_item.PurchaseItemCreate,
                         db: Session = Depends(get_db)):
    item_query = db.query(models.PurchaseItem).filter(models.PurchaseItem.purchase_item_id == item_id)
    db_item = item_query.first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Purchase item not found")

    item_query.update(updated_item.model_dump(), synchronize_session=False)
    db.commit()
    return item_query.first()



@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_purchase_item(item_id: int, db: Session = Depends(get_db)):
    item_query = db.query(models.PurchaseItem).filter(models.PurchaseItem.purchase_item_id == item_id)
    db_item = item_query.first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Purchase item not found")

    item_query.delete(synchronize_session=False)
    db.commit()
    return None