from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import AgentTraits
from app.api.v1.endpoints.platform_core_apis import AgentTraitsResponse, AgentTraitsCreate, AgentTraitsUpdate

router = APIRouter()

@router.get('/agent_traits/', response_model=List[AgentTraitsResponse])
def get_agent_traits(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    agent_traits = db.query(AgentTraits).offset(skip).limit(limit).all()
    return agent_traits

@router.get('/agent_traits/{item_id}', response_model=AgentTraitsResponse)
def get_agent_traits_by_id(item_id: UUID, db: Session = Depends(get_db)):
    agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    return agent_traits

@router.post('/agent_traits/', response_model=AgentTraitsResponse)
def create_agent_traits(item: AgentTraitsCreate, db: Session = Depends(get_db)):
    db_agent_traits = AgentTraits(**item.dict())
    db.add(db_agent_traits)
    db.commit()
    db.refresh(db_agent_traits)
    return db_agent_traits

@router.put('/agent_traits/{item_id}', response_model=AgentTraitsResponse)
def update_agent_traits(item_id: UUID, item: AgentTraitsUpdate, db: Session = Depends(get_db)):
    db_agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not db_agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_traits, key, value)
    db.commit()
    db.refresh(db_agent_traits)
    return db_agent_traits

@router.delete('/agent_traits/{item_id}')
def delete_agent_traits(item_id: UUID, db: Session = Depends(get_db)):
    db_agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not db_agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    db.delete(db_agent_traits)
    db.commit()
    return {'message': 'AgentTraits deleted successfully'}


