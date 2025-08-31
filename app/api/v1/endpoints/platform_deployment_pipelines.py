from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import DeploymentPipelines
from app.api.v1.endpoints.platform_core_apis import DeploymentPipelinesResponse, DeploymentPipelinesCreate, DeploymentPipelinesUpdate

router = APIRouter()

@router.get('/deployment_pipelines/', response_model=List[DeploymentPipelinesResponse])
def get_deployment_pipelines(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    deployment_pipelines = db.query(DeploymentPipelines).offset(skip).limit(limit).all()
    return deployment_pipelines

@router.get('/deployment_pipelines/{item_id}', response_model=DeploymentPipelinesResponse)
def get_deployment_pipelines_by_id(item_id: UUID, db: Session = Depends(get_db)):
    deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    return deployment_pipelines

@router.post('/deployment_pipelines/', response_model=DeploymentPipelinesResponse)
def create_deployment_pipelines(item: DeploymentPipelinesCreate, db: Session = Depends(get_db)):
    db_deployment_pipelines = DeploymentPipelines(**item.dict())
    db.add(db_deployment_pipelines)
    db.commit()
    db.refresh(db_deployment_pipelines)
    return db_deployment_pipelines

@router.put('/deployment_pipelines/{item_id}', response_model=DeploymentPipelinesResponse)
def update_deployment_pipelines(item_id: UUID, item: DeploymentPipelinesUpdate, db: Session = Depends(get_db)):
    db_deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not db_deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_deployment_pipelines, key, value)
    db.commit()
    db.refresh(db_deployment_pipelines)
    return db_deployment_pipelines

@router.delete('/deployment_pipelines/{item_id}')
def delete_deployment_pipelines(item_id: UUID, db: Session = Depends(get_db)):
    db_deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not db_deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    db.delete(db_deployment_pipelines)
    db.commit()
    return {'message': 'DeploymentPipelines deleted successfully'}


