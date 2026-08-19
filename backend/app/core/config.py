from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application configuration settings."""
    
    # Database settings
    DATABASE_URL: str = "postgresql://monitor:monitor@localhost:5432/monitoring"
    
    # API settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "System Monitoring Dashboard"
    
    # Metric collection settings
    COLLECTION_INTERVAL: int = 5  # seconds
    
    # CORS settings
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
