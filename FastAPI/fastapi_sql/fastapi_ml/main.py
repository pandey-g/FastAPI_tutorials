from fastapi import FastAPI
from schemas import InputSchema, OutputSchema
from predict import make_prediction,make_predictions
from typing import List

app = FastAPI()

@app.get('/')
def index():
    return {'message': 'Welcome to the House Price Prediction API'}

@app.post('/predict', response_model=OutputSchema)
async def make_prediction_endpoint(input_data: InputSchema):
    prediction = make_prediction(input_data.model_dump())
    return OutputSchema(predicted_price=round(prediction, 2))


@app.post("/predictions",response_model=List[OutputSchema])
async def make_batch_prediction(input_data: List[InputSchema]):
    predictions = make_predictions([x.model_dump() for x in input_data])
    return [OutputSchema(predicted_price=round(x, 2)) for x in predictions]

