import redis
import joblib
import hashlib
import json
from fastapi import FastAPI
from pydantic import BaseModel
import redis

app = FastAPI()
redis_client = redis.Redis(host='localhost', port=6379, db=0)

model = joblib.load("model.joblib")


class IrisFlowers(BaseModel):
    SepalLengthCm: float
    SepalWidthCm: float
    PetalLengthCm: float
    PetalWidthCm: float

    def to_list(self):
        return [[
            self.SepalLengthCm,
            self.SepalWidthCm,
            self.PetalLengthCm,
            self.PetalWidthCm
        ]]
    
    def cache_key(self):
        raw = json.dumps(self.model_dump(), sort_keys = True)
        return f"Predict: {hashlib.sha256(raw.encode()).hexdigest()}"
    

@app.post("/predict")
def predict(data: IrisFlowers):
    features = data.to_list()
    key = data.cache_key()
    if redis_client.get(key):
        print("Got data from cache")
        return json.loads(redis_client.get(key))
    
    prediction = model.predict(features)[0]
    print(f"type of prediction: {type(prediction)}")
    redis_client.set(key, json.dumps({"prediction": int(prediction)}), ex = 3600)
    return {"prediction": int(prediction)}