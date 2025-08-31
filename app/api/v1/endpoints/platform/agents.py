from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import require_admin_on_write
from app.models.platform_core_models import Agents
from app.api.v1.endpoints.platform_core_apis import AgentsResponse, AgentsCreate, AgentsUpdate

router = APIRouter(dependencies=[Depends(require_admin_on_write('platform_admin','platform_manager'))])

@router.get('/agents/', response_model=List[AgentsResponse])
def get_agents(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    agents = db.query(Agents).offset(skip).limit(limit).all()
    return agents

@router.get('/agents/{item_id}', response_model=AgentsResponse)
def get_agents_by_id(item_id: UUID, db: Session = Depends(get_db)):
    agents = db.query(Agents).filter(Agents.id == item_id).first()
    if not agents:
        raise HTTPException(status_code=404, detail='Agents not found')
    return agents

@router.post('/agents/', response_model=AgentsResponse)
def create_agents(item: AgentsCreate, db: Session = Depends(get_db)):
    db_agents = Agents(**item.dict())
    db.add(db_agents)
    db.commit()
    db.refresh(db_agents)
    return db_agents

@router.put('/agents/{item_id}', response_model=AgentsResponse)
def update_agents(item_id: UUID, item: AgentsUpdate, db: Session = Depends(get_db)):
    db_agents = db.query(Agents).filter(Agents.id == item_id).first()
    if not db_agents:
        raise HTTPException(status_code=404, detail='Agents not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agents, key, value)
    db.commit()
    db.refresh(db_agents)
    return db_agents

@router.delete('/agents/{item_id}')
def delete_agents(item_id: UUID, db: Session = Depends(get_db)):
    db_agents = db.query(Agents).filter(Agents.id == item_id).first()
    if not db_agents:
        raise HTTPException(status_code=404, detail='Agents not found')
    db.delete(db_agents)
    db.commit()
    return {'message': 'Agents deleted successfully'}


