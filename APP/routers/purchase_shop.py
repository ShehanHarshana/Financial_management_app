from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database.database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/purchase-shops",
    tags=['Purchasing shop']
)


@router.post("/", response_model=schemas.purchase_shop.PurchaseShopResponse)
def create_purchase_shop(shop: schemas.purchase_shop.PurchaseShopCreate, db: Session = Depends(get_db)):
    new_shop = models.PurchaseShop(**shop.model_dump())
    db.add(new_shop)
    db.commit()
    db.refresh(new_shop)
    return new_shop

@router.put("/{shop_id}", response_model=schemas.purchase_shop.PurchaseShopResponse)
def update_purchase_shop(shop_id: int, updated_shop: schemas.purchase_shop.PurchaseShopCreate, db: Session = Depends(get_db)):
    shop_query = db.query(models.PurchaseShop).filter(models.PurchaseShop.shop_id == shop_id)
    shop = shop_query.first()

    if not shop:
        raise HTTPException(status_code=404, detail="Shop not found")

    shop_query.update(updated_shop.model_dump(), synchronize_session=False)
    db.commit()
    return shop_query.first()


@router.delete("/{shop_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_purchase_shop(shop_id: int, db: Session = Depends(get_db)):
    shop_query = db.query(models.PurchaseShop).filter(models.PurchaseShop.shop_id == shop_id)
    shop = shop_query.first()

    if not shop:
        raise HTTPException(status_code=404, detail="Shop not found")

    shop_query.delete(synchronize_session=False)
    db.commit()
    return None