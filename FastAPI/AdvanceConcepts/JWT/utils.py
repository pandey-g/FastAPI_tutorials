"""
    1) The purpose of this module is to encapsulate utility functions related to user data and password hashing/verification
    2) Acts as a helper module that makes the codebase more modular and reusable
"""

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


fake_user_db = [
    {
        "Law":{
            "username":"Law",
            "password": pwd_context.hash("law123")
        }
    }
]


def get_user(username: str):
    for user in fake_user_db:
        user_data = user.get(username)
        if user_data is not None:
            return user_data
    return None

def verifyf_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)