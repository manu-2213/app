"""Configuration settings for FastAPI backend."""

from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    """Application settings from environment variables."""
    
    # Supabase
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_JWT_SECRET: str
    
    # Server
    DEBUG: bool = False
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 4
    
    # CORS
    CORS_ORIGINS: list[str] = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: list[str] = ["*"]
    CORS_HEADERS: list[str] = ["*"]
    
    # Game config
    STARTING_BUDGET: float = 100_000
    STOCKS: list[str] = [f"stock_{i}" for i in range(1, 10)]
    TOTAL_ROUNDS: int = 9
    MAX_TEAMS: int = 100
    MIN_SHARES: int = 10
    ADMIN_PASSWORD: str = "admin123"  # Change in production!
    
    # WebSocket settings
    WS_HEARTBEAT_INTERVAL: int = 30  # seconds
    WS_MAX_CONNECTIONS: int = 500
    
    # Database
    DB_POOL_SIZE: int = 20
    DB_ECHO: bool = False
    
    # API rate limits
    RATE_LIMIT_TRADES_PER_SECOND: int = 100
    RATE_LIMIT_SUBMISSIONS_PER_SECOND: int = 50
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()

# Game constants (same as original app)
STARTING_BUDGET = settings.STARTING_BUDGET
STOCKS = settings.STOCKS
TOTAL_ROUNDS = settings.TOTAL_ROUNDS
MAX_TEAMS = settings.MAX_TEAMS
MIN_SHARES = settings.MIN_SHARES
ADMIN_PASSWORD = settings.ADMIN_PASSWORD
