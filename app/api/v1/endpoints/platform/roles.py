from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import require_admin_on_write
from app.models.platform_core_models import Roles
from app.api.v1.endpoints.platform_core_apis import RolesResponse, RolesCreate, RolesUpdate

router = APIRouter(dependencies=[Depends(require_admin_on_write('platform_admin'))])

@router.get('/roles/', response_model=List[RolesResponse])
def get_roles(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    roles = db.query(Roles).offset(skip).limit(limit).all()
    return roles

@router.get('/roles/{item_id}', response_model=RolesResponse)
def get_roles_by_id(item_id: UUID, db: Session = Depends(get_db)):
    roles = db.query(Roles).filter(Roles.id == item_id).first()
    if not roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    return roles

@router.post('/roles/', response_model=RolesResponse)
def create_roles(item: RolesCreate, db: Session = Depends(get_db)):
    db_roles = Roles(**item.dict())
    db.add(db_roles)
    db.commit()
    db.refresh(db_roles)
    return db_roles

@router.put('/roles/{item_id}', response_model=RolesResponse)
def update_roles(item_id: UUID, item: RolesUpdate, db: Session = Depends(get_db)):
    db_roles = db.query(Roles).filter(Roles.id == item_id).first()
    if not db_roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_roles, key, value)
    db.commit()
    db.refresh(db_roles)
    return db_roles

@router.delete('/roles/{item_id}')
def delete_roles(item_id: UUID, db: Session = Depends(get_db)):
    db_roles = db.query(Roles).filter(Roles.id == item_id).first()
    if not db_roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    db.delete(db_roles)
    db.commit()
    return {'message': 'Roles deleted successfully'}


