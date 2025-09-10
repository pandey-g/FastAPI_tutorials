from fastapi import FastAPI, HTTPException, status,Depends
from auth import create_access_token, verify_token
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from utils import get_user, verifyf_password
from models import UserInDB

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/token")
def login(form_data : OAuth2PasswordRequestForm = Depends()):
    user = get_user(form_data.username)
    print("=================user===============")
    print(user)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Username"
        )
    if not verifyf_password(form_data.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Password"
        )
    
    access_token = create_access_token({'sub': form_data.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/users")
def read_users(token: str = Depends(oauth2_scheme)):
    username = verify_token(token)
    return {"username": username}