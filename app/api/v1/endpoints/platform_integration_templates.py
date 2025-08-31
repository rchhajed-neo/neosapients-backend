from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import IntegrationTemplates
from app.api.v1.endpoints.platform_core_apis import IntegrationTemplatesResponse, IntegrationTemplatesCreate, IntegrationTemplatesUpdate

router = APIRouter()

@router.get('/integration_templates/', response_model=List[IntegrationTemplatesResponse])
def get_integration_templates(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    integration_templates = db.query(IntegrationTemplates).offset(skip).limit(limit).all()
    return integration_templates

@router.get('/integration_templates/{item_id}', response_model=IntegrationTemplatesResponse)
def get_integration_templates_by_id(item_id: UUID, db: Session = Depends(get_db)):
    integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    return integration_templates

@router.post('/integration_templates/', response_model=IntegrationTemplatesResponse)
def create_integration_templates(item: IntegrationTemplatesCreate, db: Session = Depends(get_db)):
    db_integration_templates = IntegrationTemplates(**item.dict())
    db.add(db_integration_templates)
    db.commit()
    db.refresh(db_integration_templates)
    return db_integration_templates

@router.put('/integration_templates/{item_id}', response_model=IntegrationTemplatesResponse)
def update_integration_templates(item_id: UUID, item: IntegrationTemplatesUpdate, db: Session = Depends(get_db)):
    db_integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not db_integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_integration_templates, key, value)
    db.commit()
    db.refresh(db_integration_templates)
    return db_integration_templates

@router.delete('/integration_templates/{item_id}')
def delete_integration_templates(item_id: UUID, db: Session = Depends(get_db)):
    db_integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not db_integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    db.delete(db_integration_templates)
    db.commit()
    return {'message': 'IntegrationTemplates deleted successfully'}


