from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import Session
from models import Employee
import schemas, crud
from database import Base, engine, SessionLocal
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/employees", response_model = schemas.EmployeeOut)
def create_employee(employee: schemas.EmployeeCreate,db = Depends(get_db)):
    return crud.create_employee(db=db, employee=employee)


@app.get("/employees",response_model = List[schemas.EmployeeOut])
def get_employees(db = Depends(get_db)):
    return crud.get_employees(db = db)


@app.get("/employees/{id}", response_model = schemas.EmployeeOut)
def get_employee(id: int, db = Depends(get_db)):
    employee =  crud.get_employee(db=db, id=id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@app.put("/employees/{id}", response_model = schemas.EmployeeOut)
def update_employee(id: int, employee: schemas.EmployeeUpdate, db = Depends(get_db)):
    employee = crud.update_employee(db=db, id=id, employee=employee)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@app.delete("/employees/{id}", response_model = dict)
def delete_employee(id: int, db = Depends(get_db)):
    employee = crud.delete_employee(db=db, id=id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted"}