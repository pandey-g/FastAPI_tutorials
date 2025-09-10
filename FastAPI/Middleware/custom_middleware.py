from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
import time

app = FastAPI()

class TimerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        """
        call_next function actually calls the next middleware in the stack
        if there is no middleware between current middleware and route handler
        it directly calls the route handler
        """

        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        return response


app.add_middleware(TimerMiddleware)

@app.get("/hello")
async def hello():
    for _ in range(10000000):
        continue
    return {"message": "Hello World!"} 



"""
#for three custom middlewares
from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
import time
import logging

app = FastAPI()

# 1. Timer Middleware
class TimerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = f"{process_time:.4f}s"
        return response

# 2. Custom Header Middleware
class CustomHeaderMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Custom-Header"] = "MyAppMiddleware"
        return response

# 3. Logging Middleware
class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        logging.info(f"➡️ Request: {request.method} {request.url.path}")
        response = await call_next(request)
        logging.info(f"⬅️ Response: status_code={response.status_code}")
        return response


# Register Middlewares in stack order
app.add_middleware(LoggingMiddleware)
app.add_middleware(CustomHeaderMiddleware)
app.add_middleware(TimerMiddleware)


@app.get("/hello")
async def hello():
    for _ in range(10_000_000):
        continue
    return {"message": "Hello World!"}

"""