from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import SessionLocal
from ..schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from ..crud import *
from ..auth import get_current_user

router = APIRouter(prefix="/api/employees", dependencies=[Depends(get_current_user)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", status_code=201, response_model=EmployeeResponse)
def create(emp: EmployeeCreate, db: Session = Depends(get_db)):
    return create_employee(db, emp)

@router.get("/", response_model=List[EmployeeResponse])
def list_all(
    department: Optional[str] = None,
    role: Optional[str] = None,
    page: int = 1,
    db: Session = Depends(get_db)
):
    return list_employees(db, department, role, page)

@router.get("/{id}", response_model=EmployeeResponse)
def retrieve(id: int, db: Session = Depends(get_db)):
    return get_employee(db, id)

@router.put("/{id}", response_model=EmployeeResponse)
def update(id: int, emp: EmployeeUpdate, db: Session = Depends(get_db)):
    return update_employee(db, id, emp)

@router.delete("/{id}", status_code=204)
def delete(id: int, db: Session = Depends(get_db)):
    delete_employee(db, id)
