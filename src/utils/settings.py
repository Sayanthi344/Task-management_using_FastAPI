from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str
    EXP_TIME_MINUTES: int
    DB_CONNECTION: str  # ✅ matches .env exactly

    model_config = {"env_file": ".env"}

settings = Settings()