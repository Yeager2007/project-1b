import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Adzuna API credentials
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")
