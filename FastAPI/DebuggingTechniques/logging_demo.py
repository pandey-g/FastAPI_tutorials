import logging
from logging.handlers import RotatingFileHandler
from fastapi import FastAPI

app = FastAPI()

# Create a logger object
logger = logging.getLogger(__name__)

# Set the overall logging level to DEBUG to capture all messages
logger.setLevel(logging.DEBUG)

# Create a file handler with rotation logic
file_handler = RotatingFileHandler(
    "app.log", maxBytes=300, backupCount=3
)

# Set the file handler's logging level to DEBUG
file_handler.setLevel(logging.DEBUG)

# Create a formatter for the log messages
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

# Add the formatter to the handler
file_handler.setFormatter(formatter)

# Add the handler to the logger
logger.addHandler(file_handler)

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {"message": "Hello World"}

@app.get("/debug")
def debug_logger():
    # This will now appear in your log file
    logger.debug("This is a debug message") 
    return {"message": "Debug message logged"}

@app.get("/info")
def info_logger():
    # This will also appear in your log file
    logger.info("This is an info message")
    return {"message": "Info message logged"}