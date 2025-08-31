from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import Environments
from app.api.v1.endpoints.platform_core_apis import EnvironmentsResponse, EnvironmentsCreate, EnvironmentsUpdate

router = APIRouter()

@router.get('/environments/', response_model=List[EnvironmentsResponse])
def get_environments(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    environments = db.query(Environments).offset(skip).limit(limit).all()
    return environments

@router.get('/environments/{item_id}', response_model=EnvironmentsResponse)
def get_environments_by_id(item_id: UUID, db: Session = Depends(get_db)):
    environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    return environments

@router.post('/environments/', response_model=EnvironmentsResponse)
def create_environments(item: EnvironmentsCreate, db: Session = Depends(get_db)):
    db_environments = Environments(**item.dict())
    db.add(db_environments)
    db.commit()
    db.refresh(db_environments)
    return db_environments

@router.put('/environments/{item_id}', response_model=EnvironmentsResponse)
def update_environments(item_id: UUID, item: EnvironmentsUpdate, db: Session = Depends(get_db)):
    db_environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not db_environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_environments, key, value)
    db.commit()
    db.refresh(db_environments)
    return db_environments

@router.delete('/environments/{item_id}')
def delete_environments(item_id: UUID, db: Session = Depends(get_db)):
    db_environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not db_environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    db.delete(db_environments)
    db.commit()
    return {'message': 'Environments deleted successfully'}


