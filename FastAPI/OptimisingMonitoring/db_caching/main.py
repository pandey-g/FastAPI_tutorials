import sqlite3
import redis
import hashlib
import json
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class UserQuery(BaseModel):
    userId: int

def get_db_connection():
    conn = sqlite3.connect("db.sqlite3")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER
        )
    """)
    
    cursor.execute("INSERT INTO USERS (id, name, age) VALUES(7, 'Law', 21)")
    cursor.execute("INSERT INTO USERS (id, name, age) VALUES(8, 'kush', 21)")
    cursor.execute("INSERT INTO USERS (id, name, age) VALUES(9, 'bikesh', 21)")
    conn.commit()
    conn.close()

init_db()

redis_client = redis.Redis(host='localhost', port=6379, db=0)


def make_cache_key(user_id):
    raw = f"user:{user_id}"
    return hashlib.sha256(raw.encode()).hexdigest()

@app.post("/get_users")
def get_user(user_id: UserQuery):
    key = make_cache_key(user_id.userId)
    cached_data = redis_client.get(key)
    if cached_data:
        print("Got data in cache")
        return json.loads(cached_data)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id.userId,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return {"error": "User not found"}
    result = {"id": row["id"], "name": row["name"], "age": row["age"]}
    redis_client.set(key, json.dumps(result), ex = 3600)
    print("Fetched from db and also cached")
    return result