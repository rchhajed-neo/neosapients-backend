from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import Tenants
from app.api.v1.endpoints.platform_core_apis import TenantsResponse, TenantsCreate, TenantsUpdate

router = APIRouter()

@router.get('/tenants/', response_model=List[TenantsResponse])
def get_tenants(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    tenants = db.query(Tenants).offset(skip).limit(limit).all()
    return tenants

@router.get('/tenants/{item_id}', response_model=TenantsResponse)
def get_tenants_by_id(item_id: UUID, db: Session = Depends(get_db)):
    tenants = db.query(Tenants).filter(Tenants.id == item_id).first()
    if not tenants:
        raise HTTPException(status_code=404, detail='Tenants not found')
    return tenants

@router.post('/tenants/', response_model=TenantsResponse)
def create_tenants(item: TenantsCreate, db: Session = Depends(get_db)):
    db_tenants = Tenants(**item.dict())
    db.add(db_tenants)
    db.commit()
    db.refresh(db_tenants)
    return db_tenants

@router.put('/tenants/{item_id}', response_model=TenantsResponse)
def update_tenants(item_id: UUID, item: TenantsUpdate, db: Session = Depends(get_db)):
    db_tenants = db.query(Tenants).filter(Tenants.id == item_id).first()
    if not db_tenants:
        raise HTTPException(status_code=404, detail='Tenants not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_tenants, key, value)
    db.commit()
    db.refresh(db_tenants)
    return db_tenants

@router.delete('/tenants/{item_id}')
def delete_tenants(item_id: UUID, db: Session = Depends(get_db)):
    db_tenants = db.query(Tenants).filter(Tenants.id == item_id).first()
    if not db_tenants:
        raise HTTPException(status_code=404, detail='Tenants not found')
    db.delete(db_tenants)
    db.commit()
    return {'message': 'Tenants deleted successfully'}


