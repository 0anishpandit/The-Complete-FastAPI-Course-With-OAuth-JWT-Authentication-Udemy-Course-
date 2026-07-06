from fastapi import APIRouter
from fastapi import FastAPI , status, Response, HTTPException
from sqlalchemy.orm import Session
from fastapi.params import Depends
from ..database import get_db
from ..import models, schemas
from product.routers.login import get_current_user

from typing import List

router = APIRouter(
    tags=['Products'], prefix='/product'
)



##Reading the things from the database
@router.get('/products', response_model= List[schemas.DisplayProduct], )
def products(db: Session = Depends(get_db), current_user: schemas.Seller = Depends(get_current_user)):
    products = db.query(models.Product).all()
    return products

@router.get('/{id}', response_model= schemas.DisplayProduct, )
def products(id: int, response: Response ,db: Session= Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id). first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= 'Product Not Found') 
    return product

## Writing the things to database
@router.post('/', status_code=status.HTTP_201_CREATED, )
def add(request: schemas.Product, db: Session = Depends(get_db)):
    new_product = models.Product(name=request.name,description=request.description,price=request.price, seller_id=1)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return request

## Deleting the things from database
@router.delete('/{id}', )
def delete(id, db: Session = Depends(get_db)):
    db.query(models.Product).filter(models.Product.id == id).delete(synchronize_session=False)
    db.commit()
    return {'Entry Deleted'}

## Updating the products
@router.put('/{id}', )
def update(id,request: schemas.Product, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id)
    if not product.first():
        pass
    else:
        product.update(request.dict())
        db.commit()
        return {'Product updated Succesfully'}