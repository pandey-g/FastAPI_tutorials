from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    api_key: str

    class Config:
        env_file = ".env"

settings = Settings()
app = FastAPI()


def get_api_key(api_key: str = Header(...)):
    if(api_key == settings.api_key):
        return api_key
    raise HTTPException(status_code=403, detail="Invalid API key")


@app.get('/getdata')
def get_data(api_key: str = Depends(get_api_key)):
    return {"message": "Access Granted !"}