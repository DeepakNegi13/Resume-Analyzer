import os
from dotenv import load_dotenv

#load the env variable
load_dotenv()

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")
