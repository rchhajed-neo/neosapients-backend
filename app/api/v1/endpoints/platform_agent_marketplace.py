from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import AgentMarketplace
from app.api.v1.endpoints.platform_core_apis import AgentMarketplaceResponse, AgentMarketplaceCreate, AgentMarketplaceUpdate

router = APIRouter()

@router.get('/agent_marketplace/', response_model=List[AgentMarketplaceResponse])
def get_agent_marketplace(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    agent_marketplace = db.query(AgentMarketplace).offset(skip).limit(limit).all()
    return agent_marketplace

@router.get('/agent_marketplace/{item_id}', response_model=AgentMarketplaceResponse)
def get_agent_marketplace_by_id(item_id: UUID, db: Session = Depends(get_db)):
    agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    return agent_marketplace

@router.post('/agent_marketplace/', response_model=AgentMarketplaceResponse)
def create_agent_marketplace(item: AgentMarketplaceCreate, db: Session = Depends(get_db)):
    db_agent_marketplace = AgentMarketplace(**item.dict())
    db.add(db_agent_marketplace)
    db.commit()
    db.refresh(db_agent_marketplace)
    return db_agent_marketplace

@router.put('/agent_marketplace/{item_id}', response_model=AgentMarketplaceResponse)
def update_agent_marketplace(item_id: UUID, item: AgentMarketplaceUpdate, db: Session = Depends(get_db)):
    db_agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not db_agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_marketplace, key, value)
    db.commit()
    db.refresh(db_agent_marketplace)
    return db_agent_marketplace

@router.delete('/agent_marketplace/{item_id}')
def delete_agent_marketplace(item_id: UUID, db: Session = Depends(get_db)):
    db_agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not db_agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    db.delete(db_agent_marketplace)
    db.commit()
    return {'message': 'AgentMarketplace deleted successfully'}


