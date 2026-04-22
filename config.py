import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


if load_dotenv:
    load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    BASE_DIR = BASE_DIR
    UPLOAD_FOLDER = Path(os.environ.get("UPLOAD_FOLDER", BASE_DIR / "data" / "uploads"))
    MODEL_FOLDER = Path(os.environ.get("MODEL_FOLDER", BASE_DIR / "models"))
    PLOT_FOLDER = Path(os.environ.get("PLOT_FOLDER", BASE_DIR / "app" / "static" / "plots"))
    REPORT_FOLDER = Path(os.environ.get("REPORT_FOLDER", BASE_DIR / "app" / "static" / "reports"))
    DATABASE = Path(os.environ.get("DATABASE_PATH", BASE_DIR / "instance" / "automl.sqlite3"))
    MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH", 32 * 1024 * 1024))
    MAX_DATASET_ROWS = int(os.environ.get("MAX_DATASET_ROWS", 100000))
    MAX_DATASET_COLUMNS = int(os.environ.get("MAX_DATASET_COLUMNS", 200))
    ALLOWED_EXTENSIONS = {"csv"}
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true"

    @classmethod
    def validate(cls):
        if cls.SECRET_KEY == "dev-only-change-me":
            raise RuntimeError("Set a strong SECRET_KEY environment variable before production deployment.")


class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False


def get_config():
    environment = os.environ.get("FLASK_ENV", "production").lower()
    if environment in {"development", "dev"}:
        return DevelopmentConfig
    if environment in {"testing", "test"}:
        return TestingConfig
    ProductionConfig.validate()
    return ProductionConfig
