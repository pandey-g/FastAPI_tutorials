from fastapi import FastAPI
from pydantic import BaseModel
from model import model
import numpy as np

app = FastAPI()

class IrisFlowers(BaseModel):
    SepalLengthCm: float
    SepalWidthCm: float
    PetalLengthCm: float
    PetalWidthCm: float

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/predict")
async def predict(iris_flower: IrisFlowers):
    features = np.array([
        [
            iris_flower.SepalLengthCm,
            iris_flower.SepalWidthCm,
            iris_flower.PetalLengthCm,
            iris_flower.PetalWidthCm,
        ]

    ])
    prediction = model.predict(features)
    return {"prediction": int(prediction[0])}