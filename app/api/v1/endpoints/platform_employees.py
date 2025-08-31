from fastapi import APIRouter, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.platform_core_models import Employees
from app.api.v1.endpoints.platform_core_apis import EmployeesResponse, EmployeesCreate, EmployeesUpdate

router = APIRouter()

@router.get('/employees/', response_model=List[EmployeesResponse])
def get_employees(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    employees = db.query(Employees).offset(skip).limit(limit).all()
    return employees

@router.get('/employees/{item_id}', response_model=EmployeesResponse)
def get_employees_by_id(item_id: UUID, db: Session = Depends(get_db)):
    employees = db.query(Employees).filter(Employees.id == item_id).first()
    if not employees:
        raise HTTPException(status_code=404, detail='Employees not found')
    return employees

@router.post('/employees/', response_model=EmployeesResponse)
def create_employees(item: EmployeesCreate, db: Session = Depends(get_db)):
    db_employees = Employees(**item.dict())
    db.add(db_employees)
    db.commit()
    db.refresh(db_employees)
    return db_employees

@router.put('/employees/{item_id}', response_model=EmployeesResponse)
def update_employees(item_id: UUID, item: EmployeesUpdate, db: Session = Depends(get_db)):
    db_employees = db.query(Employees).filter(Employees.id == item_id).first()
    if not db_employees:
        raise HTTPException(status_code=404, detail='Employees not found')
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_employees, key, value)
    db.commit()
    db.refresh(db_employees)
    return db_employees

@router.delete('/employees/{item_id}')
def delete_employees(item_id: UUID, db: Session = Depends(get_db)):
    db_employees = db.query(Employees).filter(Employees.id == item_id).first()
    if not db_employees:
        raise HTTPException(status_code=404, detail='Employees not found')
    db.delete(db_employees)
    db.commit()
    return {'message': 'Employees deleted successfully'}
