from fastapi import FastAPI
from pydantic import BaseModel
from app.logic import is_eligible_for_loan


class Applicant(BaseModel):
    income: float
    age: int
    employment_status: str


app = FastAPI()

@app.post("/loan/eligibility")
def check_eligibility(applicant: Applicant):
    eligibility =  is_eligible_for_loan(applicant.income, applicant.age, applicant.employment_status)
    return {"eligible": eligibility}