import os
from pathlib import Path
from dotenv import load_dotenv

# Load env variables from .env
load_dotenv()

# Root directory of backend
BACKEND_DIR = Path(__file__).resolve().parent.parent

# Load configuration values with sensible defaults
PORT = int(os.getenv("PORT", 8000))
HOST = os.getenv("HOST", "127.0.0.1")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Data Directories
DATA_DIR = BACKEND_DIR / os.getenv("DATA_DIR", "data")
UPLOAD_DIR = BACKEND_DIR / os.getenv("UPLOAD_DIR", "data/uploads")
PREDICTION_DIR = BACKEND_DIR / os.getenv("PREDICTION_DIR", "data/predictions")
REPORT_DIR = BACKEND_DIR / os.getenv("REPORT_DIR", "data/reports")
HISTORY_FILE = BACKEND_DIR / os.getenv("HISTORY_FILE", "data/history.json")

# Model configurations
YOLO_MODEL_PATH = BACKEND_DIR / os.getenv("YOLO_MODEL_PATH", "trained_models/best.pt")

# Create necessary directories
for directory in [DATA_DIR, UPLOAD_DIR, PREDICTION_DIR, REPORT_DIR, YOLO_MODEL_PATH.parent]:
    directory.mkdir(parents=True, exist_ok=True)
