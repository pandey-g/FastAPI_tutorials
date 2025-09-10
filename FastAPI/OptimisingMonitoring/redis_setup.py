import redis
import redis.exceptions

redis_client = redis.Redis(host='localhost', port=6379, db=0)

try:
    if redis_client.ping():
        print("Connected to Redis")

except redis.exceptions.ConnectionError:
    print("Failed to connect to Redis")


def add_to_redis(key, value):
    redis_client.set(key, value)

def get_from_redis(key):
    return redis_client.get(key)

if __name__ == "__main__":
    add_to_redis("test_key", "law")
    print(get_from_redis("test_key").decode())