"""
1) This module handles JWT creation and verification access token
2) This is the security engine of the application
3) a) Creating an acess token after successful user authentication
   b) Verifying and decoding the access token  to authorize user accessing the protected routes
"""



from datetime import datetime, timedelta, timezone
from authlib.jose import jwt, JoseError
from fastapi import HTTPException


SECRET_KEY = "my_secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRY_MINUTES = 30

def create_access_token(data: dict):
    """
    JWT has structure like 
    {
        "Header",
        "Payload",
        "Signature"
    }
    Signature{
        <header>,<payload>,<secret_key>
    }
    """
    header = {'alg': ALGORITHM}
    exp = datetime.now(timezone.utc) + timedelta(ACCESS_TOKEN_EXPIRY_MINUTES)
    payload = data.copy()
    payload.update({'exp': exp})
    print("===========payload===========")
    print(payload)
    return jwt.encode(header, payload, SECRET_KEY).decode('utf-8')


def verify_token(token: str):
    try:
        claim = jwt.decode(token, SECRET_KEY)
        claim.validate()
        username = claim.get('sub')
        if username is None:
            raise HTTPException(status_code=400, detail="Token missing")
        return username
    except JoseError:
        raise HTTPException(status_code=401, detail="Invalid token")
    