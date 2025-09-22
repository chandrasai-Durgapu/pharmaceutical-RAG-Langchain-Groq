import os
from dotenv import load_dotenv

load_dotenv()  # this reads .env
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables. Did you create a .env file?")
