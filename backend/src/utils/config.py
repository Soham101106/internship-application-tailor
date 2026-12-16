import os
from dotenv import load_dotenv
# loading the .env file
load_dotenv()
# fetch the gemini api key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# get the models
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)
# if not fetched throw error
if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found!")