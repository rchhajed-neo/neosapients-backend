from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import AgentTemplates
from app.api.v1.endpoints.platform_core_apis import AgentTemplatesResponse, AgentTemplatesCreate, AgentTemplatesUpdate

router = APIRouter()

@router.get('/agent_templates/', response_model=List[AgentTemplatesResponse])
def get_agent_templates(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    agent_templates = db.query(AgentTemplates).offset(skip).limit(limit).all()
    return agent_templates

@router.get('/agent_templates/{item_id}', response_model=AgentTemplatesResponse)
def get_agent_templates_by_id(item_id: UUID, db: Session = Depends(get_db)):
    agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    return agent_templates

@router.post('/agent_templates/', response_model=AgentTemplatesResponse)
def create_agent_templates(item: AgentTemplatesCreate, db: Session = Depends(get_db)):
    db_agent_templates = AgentTemplates(**item.dict())
    db.add(db_agent_templates)
    db.commit()
    db.refresh(db_agent_templates)
    return db_agent_templates

@router.put('/agent_templates/{item_id}', response_model=AgentTemplatesResponse)
def update_agent_templates(item_id: UUID, item: AgentTemplatesUpdate, db: Session = Depends(get_db)):
    db_agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not db_agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_templates, key, value)
    db.commit()
    db.refresh(db_agent_templates)
    return db_agent_templates

@router.delete('/agent_templates/{item_id}')
def delete_agent_templates(item_id: UUID, db: Session = Depends(get_db)):
    db_agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not db_agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    db.delete(db_agent_templates)
    db.commit()
    return {'message': 'AgentTemplates deleted successfully'}


