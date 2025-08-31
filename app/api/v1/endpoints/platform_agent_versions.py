from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import AgentVersions
from app.api.v1.endpoints.platform_core_apis import AgentVersionsResponse, AgentVersionsCreate, AgentVersionsUpdate

router = APIRouter()

@router.get('/agent_versions/', response_model=List[AgentVersionsResponse])
def get_agent_versions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    agent_versions = db.query(AgentVersions).offset(skip).limit(limit).all()
    return agent_versions

@router.get('/agent_versions/{item_id}', response_model=AgentVersionsResponse)
def get_agent_versions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    return agent_versions

@router.post('/agent_versions/', response_model=AgentVersionsResponse)
def create_agent_versions(item: AgentVersionsCreate, db: Session = Depends(get_db)):
    db_agent_versions = AgentVersions(**item.dict())
    db.add(db_agent_versions)
    db.commit()
    db.refresh(db_agent_versions)
    return db_agent_versions

@router.put('/agent_versions/{item_id}', response_model=AgentVersionsResponse)
def update_agent_versions(item_id: UUID, item: AgentVersionsUpdate, db: Session = Depends(get_db)):
    db_agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not db_agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_versions, key, value)
    db.commit()
    db.refresh(db_agent_versions)
    return db_agent_versions

@router.delete('/agent_versions/{item_id}')
def delete_agent_versions(item_id: UUID, db: Session = Depends(get_db)):
    db_agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not db_agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    db.delete(db_agent_versions)
    db.commit()
    return {'message': 'AgentVersions deleted successfully'}


