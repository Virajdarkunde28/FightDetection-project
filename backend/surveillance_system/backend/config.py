import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

SECRET_KEY = "surveillance-secret-key"

DATABASE_PATH = os.path.join(
    PROJECT_ROOT,
    "data",
    "surveillance.db"
)

KNOWN_FACES_PATH = os.path.join(
    PROJECT_ROOT,
    "known_faces"
)

EVIDENCE_PATH = os.path.join(
    PROJECT_ROOT,
    "evidence"
)

BLOCKCHAIN_PATH = os.path.join(
    PROJECT_ROOT,
    "blockchain"
)

LOG_PATH = os.path.join(
    PROJECT_ROOT,
    "logs"
)

BACKUP_PATH = os.path.join(
    PROJECT_ROOT,
    "backup"
)

WEAPON_MODEL_PATH = os.path.join(
    PROJECT_ROOT,
    "ai_engine",
    "models",
    "yolov8n-weapons.pt"
)

FIGHT_MODEL_PATH = os.path.join(
    PROJECT_ROOT,
    "ai_engine",
    "models",
    "yolov8n-activity.pt"
)

DEFAULT_CAMERA_SOURCE = 0

FACE_THRESHOLD = 0.75
WEAPON_THRESHOLD = 0.60
FIGHT_THRESHOLD = 0.60

ALERT_COOLDOWN_SECONDS = 30