from pydantic_settings import BaseSettings
from pydantic import field_validator, model_validator 
from typing import List, Optional
import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file in project root (only if not in Docker)
if not os.path.exists('/.dockerenv'):
    # Get the project root directory (2 levels up from app/core/)
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    env_path = os.path.join(project_root, '.env')
    if os.path.exists(env_path):
        load_dotenv(env_path)

# Set up logging
logger = logging.getLogger(__name__)

class DatabaseSettings(BaseSettings):
    """Database configuration settings"""
    URL: str = ""
    POOL_SIZE: int = 10
    MAX_OVERFLOW: int = 20
    
    # PostgreSQL specific settings
    POSTGRES_USER: str = ""
    POSTGRES_PASSWORD: str = ""
    POSTGRES_DB: str = ""
    POSTGRES_HOST: str = ""
    POSTGRES_PORT: str = ""
    POSTGRES_VERSION: str = ""
    
    # AWS/RDS settings
    AWS_REGION: str = "us-east-1"
    RDS_ENDPOINT: str = ""
    RDS_PORT: str = "5432"
    SSL_MODE: str = "disable"
    MAX_CONNECTIONS: str = "20"
    IDLE_TIMEOUT: str = "30000"
    
    @field_validator("URL", mode="before")
    @classmethod
    def _compose_database_url(cls, value):
        if not value:
            user = os.getenv("POSTGRES_USER")
            password = os.getenv("POSTGRES_PASSWORD")
            host = os.getenv("POSTGRES_HOST")
            port = os.getenv("POSTGRES_PORT")
            db = os.getenv("POSTGRES_DB")
            if user and password and host and port and db:
                return f"postgresql://{user}:{password}@{host}:{port}/{db}"
        return value

class RedisSettings(BaseSettings):
    """Redis configuration settings"""
    URL: str = "redis://localhost:6379/0"
    HOST: str = "redis"
    PORT: str = "6379"

class JWTSettings(BaseSettings):
    """JWT configuration settings"""
    # For HS* algorithms
    SECRET_KEY: Optional[str] = None

    # For RS* algorithms
    PRIVATE_KEY: Optional[str] = None  # PEM content
    PUBLIC_KEY: Optional[str] = None   # PEM content
    PRIVATE_KEY_PATH: Optional[str] = None  # Path to PEM file
    PUBLIC_KEY_PATH: Optional[str] = None   # Path to PEM file

    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    @model_validator(mode="after")
    def _validate_keys_for_algorithm(self) -> "JWTSettings":
        alg = (self.ALGORITHM or "").upper()
        if alg.startswith("RS"):
            has_private = bool(self.PRIVATE_KEY or self.PRIVATE_KEY_PATH)
            has_public = bool(self.PUBLIC_KEY or self.PUBLIC_KEY_PATH)
            if not (has_private and has_public):
                raise ValueError("RS* algorithm requires PRIVATE_KEY(+/_PATH) and PUBLIC_KEY(+/_PATH)")
        elif alg.startswith("HS"):
            if not self.SECRET_KEY:
                raise ValueError("HS* algorithm requires SECRET_KEY to be set")
        else:
            raise ValueError(f"Unsupported JWT algorithm: {self.ALGORITHM}")
        return self

class SecuritySettings(BaseSettings):
    """General app security settings (legacy/other uses)."""
    SECRET_KEY: Optional[str] = None
    ALGORITHM: str = "HS256"

    @model_validator(mode="after")
    def _validate_secret(self) -> "SecuritySettings":
        if not self.SECRET_KEY:
            # Keep strict: require it to be set for apps that still rely on it
            raise ValueError("SECURITY.SECRET_KEY must be set via environment")
        return self

class ApplicationSettings(BaseSettings):
    """Application configuration settings"""
    NAME: str = "NeoSapients API"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENV: str = "development"
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    
    # CORS
    ALLOWED_HOSTS: str = "*"
    
    # API
    API_V1_STR: str = "/api/v1"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Multi-tenancy
    DEFAULT_TENANT: str = "acmecorp"

class DockerSettings(BaseSettings):
    """Docker/Container configuration settings"""
    CONTAINER_NAME: str = ""
    RESTART_POLICY: str = ""
    POSTGRES_VOLUME: str = ""
    POSTRES_PORT: str = ""
    NETWORK_NAME: str = ""

class Settings(BaseSettings):
    """Main application settings"""
    app: ApplicationSettings = ApplicationSettings()
    db: DatabaseSettings = DatabaseSettings()
    redis: RedisSettings = RedisSettings()
    jwt: JWTSettings = JWTSettings()
    security: SecuritySettings = SecuritySettings()
    docker: DockerSettings = DockerSettings()
    
    class Config:
        env_file = ".env" if not os.path.exists('/.dockerenv') else None
        case_sensitive = True
        extra = "allow"

# Create settings instance
settings = Settings()

if ApplicationSettings().DEBUG:
    # Log configuration for debugging
    logger.info("Database Configuration:")
    logger.info(f"  DATABASE_URL: {settings.db.URL}")
    logger.info(f"  POSTGRES_HOST: {settings.db.POSTGRES_HOST}")
    logger.info(f"  POSTGRES_PORT: {settings.db.POSTGRES_PORT}")
    logger.info(f"  POSTGRES_USER: {settings.db.POSTGRES_USER}")
    logger.info(f"  POSTGRES_DB: {settings.db.POSTGRES_DB}")
    logger.info("  Environment variables:")
    logger.info(f"    DATABASE_URL env: {os.getenv('DATABASE_URL', 'Not set')}")
    logger.info(f"    POSTGRES_HOST env: {os.getenv('POSTGRES_HOST', 'Not set')}")
    logger.info(f"    Running in Docker: {os.path.exists('/.dockerenv')}")
    logger.info(f"    Current working directory: {os.getcwd()}")
    logger.info(f"    .env file exists: {os.path.exists('../.env')}")
