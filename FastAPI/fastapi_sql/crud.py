from sqlalchemy.orm import Session
from models import Employee
import schemas

def get_employees(db: Session,limit: int = 100):
    return db.query(Employee).all()


def get_employee(db: Session, id: int):

    return db.query(Employee).filter(Employee.id == id).first()

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = Employee(
        name = employee.name,
        email = employee.email
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def update_employee(db: Session, id: int, employee: schemas.EmployeeUpdate):
    db_employee = db.query(Employee).filter(Employee.id == id).first()

    if db_employee:
        db_employee.name = employee.name
        db_employee.email = employee.email
        db.commit()
        db.refresh(db_employee)

    return db_employee

def delete_employee(db: Session, id: int):
    db_employee = db.query(Employee).filter(Employee.id == id).first()

    if db_employee:
        db.delete(db_employee)
        db.commit()

    return db_employee