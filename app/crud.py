from sqlalchemy.orm import Session
from fastapi import HTTPException
from .model import Employee
from .schemas import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, emp: EmployeeCreate):
    if db.query(Employee).filter(Employee.email == emp.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    employee = Employee(**emp.dict())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee

def get_employee(db: Session, emp_id: int):
    employee = db.query(Employee).filter(Employee.id == emp_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

def list_employees(db: Session, department, role, page: int):
    query = db.query(Employee)
    if department:
        query = query.filter(Employee.department == department)
    if role:
        query = query.filter(Employee.role == role)

    return query.offset((page - 1) * 10).limit(10).all()

def update_employee(db: Session, emp_id: int, emp: EmployeeUpdate):
    employee = get_employee(db, emp_id)
    for key, value in emp.dict(exclude_unset=True).items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee

def delete_employee(db: Session, emp_id: int):
    employee = get_employee(db, emp_id)
    db.delete(employee)
    db.commit()
