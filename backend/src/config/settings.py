from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    APP_NAME: str = "实验结论复核与发布冻结工作台"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    DATABASE_URL: str = f"sqlite:///{BASE_DIR}/experiment_review.db"

    API_PREFIX: str = "/api/v1"

    MIN_SAMPLE_SIZE_THRESHOLD: int = 1000
    SAMPLE_ACHIEVEMENT_RATE_THRESHOLD: float = 0.8
    CREDIBILITY_DISCOUNT_EARLY_STOP: float = 0.15
    CREDIBILITY_DISCOUNT_ANOMALY: float = 0.1

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
