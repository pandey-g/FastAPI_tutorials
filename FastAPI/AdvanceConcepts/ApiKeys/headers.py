from fastapi import FastAPI, HTTPException, Header, Depends

app = FastAPI()


API_KEY  = "my-secret-key"

def get_api_key(api_key: str = Header(...)):
    if(api_key == API_KEY):
        return api_key
    raise HTTPException(status_code=401, detail="Invalid API key")


@app.get("/getdata")
def get_data(api_key: str = Depends(get_api_key)):
    return {"message": "Access Granted !"}