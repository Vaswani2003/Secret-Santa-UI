import os, dotenv

dotenv.load_dotenv()

API_BASE_URL = os.getenv("SANTA_API_URL", "http://localhost:8001")
USE_DUMMY_API = os.getenv("SANTA_USE_DUMMY_API", "false").lower() == "true"
API_PREFIX = os.getenv("SANTA_API_PREFIX", "/api/v1")

# Dummy-mode switch for closing the form; the real backend will provide this.
FORM_OPEN = os.getenv("SANTA_FORM_OPEN", "true").lower() == "true"
