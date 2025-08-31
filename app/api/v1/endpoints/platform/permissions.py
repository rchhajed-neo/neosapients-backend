from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import require_admin_on_write
from app.models.platform_core_models import Permissions
from app.api.v1.endpoints.platform_core_apis import PermissionsResponse, PermissionsCreate, PermissionsUpdate

router = APIRouter(dependencies=[Depends(require_admin_on_write('platform_admin'))])

@router.get('/permissions/', response_model=List[PermissionsResponse])
def get_permissions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    permissions = db.query(Permissions).offset(skip).limit(limit).all()
    return permissions

@router.get('/permissions/{item_id}', response_model=PermissionsResponse)
def get_permissions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    permissions = db.query(Permissions).filter(Permissions.id == item_id).first()
    if not permissions:
        raise HTTPException(status_code=404, detail='Permissions not found')
    return permissions

@router.post('/permissions/', response_model=PermissionsResponse)
def create_permissions(item: PermissionsCreate, db: Session = Depends(get_db)):
    db_permissions = Permissions(**item.dict())
    db.add(db_permissions)
    db.commit()
    db.refresh(db_permissions)
    return db_permissions

@router.put('/permissions/{item_id}', response_model=PermissionsResponse)
def update_permissions(item_id: UUID, item: PermissionsUpdate, db: Session = Depends(get_db)):
    db_permissions = db.query(Permissions).filter(Permissions.id == item_id).first()
    if not db_permissions:
        raise HTTPException(status_code=404, detail='Permissions not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_permissions, key, value)
    db.commit()
    db.refresh(db_permissions)
    return db_permissions

@router.delete('/permissions/{item_id}')
def delete_permissions(item_id: UUID, db: Session = Depends(get_db)):
    db_permissions = db.query(Permissions).filter(Permissions.id == item_id).first()
    if not db_permissions:
        raise HTTPException(status_code=404, detail='Permissions not found')
    db.delete(db_permissions)
    db.commit()
    return {'message': 'Permissions deleted successfully'}


