from fastapi import FastAPI, Depends, Form, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()
"""
here token is the name of the endpoint which will be called when you
clikc on right top authorize button in swagger ui and then give your name and password
a token will be generated no need to explicitly call the token endpoint to generate the token
and oauth2_scheme is used to retrieve token from header  

Here 

oauth2_scheme → extracts token from header ✅

tokenUrl → documentation hint for Swagger/OpenAPI (where to get the token) 📝
"""

"""
1) You click the "Authorize" button. This opens a dialog box.

2) You enter your username and password into the form fields.

3) You click the second "Authorize" button in the pop-up.

      a) This is the key moment. When you click this button, the Swagger UI client-side JavaScript code takes the username and password you entered and makes a POST request to the tokenUrl endpoint.

      b) In your case, this means it makes a request to /token. The data sent is username=john and password=pass123.

4) Your FastAPI /token endpoint receives this request. It validates the credentials and, if they are correct, returns the JSON response with the access_token.

5) The Swagger UI client-side JavaScript receives the response. It extracts the access_token from the JSON body.

6) The pop-up closes, and the token is now stored in Swagger UI's memory. It is not stored in a way that is immediately visible to you on the main page, but you can see that the "Authorize" button now shows a padlock icon, indicating that you are authenticated.

7) Now, when you click "Try it out" on any of your protected endpoints (like /profile), Swagger UI automatically adds the Authorization: Bearer valid_token header to the request before sending it to your server.
"""

oauth2_shceme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
def login(username: str = Form(...), password: str = Form(...)):
    if username == "john" and password == "pass123":
        return {'access_token':'valid_token', 'token_type': 'bearer'}
    
    raise HTTPException(
        status_code = 400,
        detail= "Incorrect username or password"
    )

def decode(token: str):
    if token == 'valid_token':
        return {'user_name': 'john'}
    raise HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail= "Invalid Credetials"
    )


def get_user_name(token: str = Depends(oauth2_shceme)):
    return decode(token)


@app.get('/profile')
def get_username(user: dict = Depends(get_user_name)):
    return {'Username':user['user_name']}






