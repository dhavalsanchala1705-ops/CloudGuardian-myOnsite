from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./audit.db"
    environment: str = "development"
    scan_interval: int = 30  # seconds
    mode: str = "simulation"  # or "production"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()