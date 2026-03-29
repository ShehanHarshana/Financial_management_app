from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session

from APP import models, schemas
from APP.utils import utils
from APP.database.database import get_db

router = APIRouter(
    prefix="/owners",
    tags=['Owners']
)


@router.post("/", response_model=schemas.owner.OwnerResponse)
def create_owner(owner: schemas.owner.OwnerCreate, db: Session = Depends(get_db)):

    existing_owner = db.query(models.owner.Owner).filter(models.owner.Owner.g_mail == owner.g_mail).first()
    if existing_owner:
        raise HTTPException(status_code=400, detail="Email already registered")


    hashed_pwd = utils.hash_password(owner.password)
    owner.password = hashed_pwd


    new_owner = models.owner.Owner(**owner.model_dump())
    db.add(new_owner)
    db.commit()
    db.refresh(new_owner)

    return new_owner

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_owner(id: int, db: Session = Depends(get_db)):

    owner_query = db.query(models.Owner).filter(models.Owner.owner_id == id)
    owner = owner_query.first()


    if owner is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Owner with id: {id} does not exist")


    owner_query.delete(synchronize_session=False)
    db.commit()


    return Response(status_code=status.HTTP_204_NO_CONTENT)