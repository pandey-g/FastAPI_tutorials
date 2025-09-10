from pydantic import BaseModel, EmailStr
# from typing import Optional

class EmployeBase(BaseModel):
    name: str
    email: EmailStr


class EmployeeCreate(EmployeBase):
    pass

class EmployeeUpdate(EmployeBase):
    pass

class EmployeeOut(EmployeBase):
    id: int

    class Config:
        orm_mode = True