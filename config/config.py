import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")
    TIMEOUT = int(os.getenv("TIMEOUT", 30))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
