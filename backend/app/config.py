"""
Application Configuration
Using Pydantic Settings for environment variables
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    # Application
    APP_NAME: str = "Disaster Logistics API"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_VERSION: str = "1.0.0"
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Database
    DATABASE_URL: str = "sqlite:///./disaster_logistics.db"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-please-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:19006",
        "exp://192.168.1.100:19000",
    ]
    
    # File Upload
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    UPLOAD_DIR: str = "./uploads"
    
    # AI Configuration
    AI_PRIORITY_WEIGHT_SEVERITY: float = 0.4
    AI_PRIORITY_WEIGHT_URGENCY: float = 0.35
    AI_PRIORITY_WEIGHT_POPULATION: float = 0.25
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()
