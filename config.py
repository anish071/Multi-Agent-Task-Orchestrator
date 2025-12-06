import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Model configurations
    GEMINI_MODEL = "gemini-2.0-flash-exp"
    TEMPERATURE = 0.7
    MAX_TOKENS = 2048
    
    # Agent configurations
    MAX_RETRIES = 3
    TIMEOUT = 30