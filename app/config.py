import os
import tempfile
from pydantic_settings import BaseSettings

# Place DB in local Windows temp directory to prevent UNC filesystem locking
default_db_path = os.path.join(tempfile.gettempdir(), "subledger.db").replace("\\", "/")

class Settings(BaseSettings):
    DATABASE_URL: str = f"sqlite:///{default_db_path}"
    APP_NAME: str = "SubLedger API"
    ENVIRONMENT: str = "development"

    class Config:
        env_file = ".env"

settings = Settings()