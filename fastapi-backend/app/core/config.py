from functools import lru_cache

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    """
    Global Application Configuration.
    
    All values are loaded from environment variables.
    
    This configuration is shared across:
    - FastAPI
    - PostgreSQL
    - Redis
    - Celery
    - JWT Authentication
    - SMTP
    - Open Library
    - File Storage
    - Future Integrations
    """
    
    # Application Settings
    APP_NAME: str = "Team Productivity Platform"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True
    
    # API Settings
    API_V1_PREFIX: str = "/api/v1"
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Security/JWT Settings
    SECRET_KEY: str
    
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    PASSWORD_RESET_TOKEN_EXPIRE_MINUTES: int = 15
    EMAIL_VERIFICATION_TOKEN_EXPIRE_HOURS: int = 24
    
    JWT_ISSUER: str = "team-productivity-platform"
    JWT_AUDIENCE: str = "team-productivity-users"
    
    # Database Settings
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    
    DATABASE_URL: str
    
    # Redis Settings
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    
    REDIS_URL: str
    
    # Celery Settings
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str
    
    # SMTP/Email Settings
    SMTP_HOST: str
    SMTP_PORT: int
    
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    
    SMTP_USE_TLS: bool = False
    SMTP_USE_SSL: bool = False
    
    EMAIL_FROM: str
    EMAIL_FROM_NAME: str
    
    # External APIs Settings
    OPEN_LIBRARY_BASE_URL: str = "https://openlibrary.org"
    HOLIDAYS_API_BASE_URL: str = (
        "https://date.nager.at/api/v3"
    )
    
    # Frontend/CORS Settings
    BACKEND_CORS_ORIGINS: str = "http://localhost:3000"
    ALLOW_CREDENTIALS: bool = True
    ALLOW_METHODS: list[str] = ["*"]
    ALLOW_HEADERS: list[str] = ["*"]
    
    # File Storage Settings
    STORAGE_DRIVER: str = "local"
    
    BASE_DIR: Path = Path(__file__).resolve().parents(2)
    UPLOAD_DIRECTORY: str = "uploads"
    MAX_UPLOAD_SIZE: int = 26214400
    
    # MinIO Settings
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = ""
    MINIO_SECRET_KEY: str = ""
    MINIO_BUCKET: str = ""
    MINIO_SECURE: bool = False
    
    # AWS S3 Settings
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "ap-south-1"
    AWS_BUCKET_NAME: str = ""
    
    # Cache Settings
    CACHE_DEFAULT_TTL: int = 3600
    
    # Rate Limiting Settings
    RATE_LIMIT_DEFAULT: str = "100/minute"
    
    # Logging Settings
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    LOG_FILE: str = "logs/app.log"
    LOG_JSON: bool = True
    
    # Pagination Settings
    DEFAULT_PAGE_SIZE: int = 10
    MAX_PAGE_SIZE: int = 100
    
    # Search Settings
    FUZZY_SEARCH_THRESHOLD: int = 80
    
    # Feature Flags Settings
    ENABLE_EMAIL: bool = True
    ENABLE_REDIS: bool = True
    ENABLE_CELERY: bool = True
    ENABLE_MINIO: bool = False
    ENABLE_S3: bool = False
    
    # NestJS Settings
    NESTJS_API_URL: str = "http://localhost:3001/api/v1"
    
    # HTTP Client Settings
    HTTP_TIMEOUT: int = 30
    
    # Environment
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        case_sensitive = True, 
        extra = "ignore",
    )
    
    # Computed Fields
    @computed_field
    @property
    def is_development(self) -> bool:
        return self.APP_ENV.lower() == "development"
    
    @computed_field
    @property
    def is_production(self) -> bool:
        return self.APP_ENV.lower() == "production"
    
    @computed_field
    @property
    def cors_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.BACKEND_CORS_ORIGINS.split(",")
            if origin.strip()
        ]
    
    @computed_field
    @property
    def is_testing(self) -> bool:
        return self.APP_ENV.lower() =="testing"
    
    @computed_field
    @property
    def is_debug(self) -> bool:
        return self.APP_DEBUG
    
    @computed_field
    @property
    def upload_path(self) -> Path:
        """
        Absolute path to the upload directory.
        """
        return self.BASE_DIR / self.UPLOAD_DIRECTORY
    
    @computed_field
    @property
    def cors_origin(self) -> list[str]:
        """
        Parse comma-separated CORS origins.
        """
        return [
            origin.strip()
            for origin in self.BACKEND_CORS_ORIGINS.split(",")
            if origin.strip()
        ]
        
    @computed_field
    @property
    def async_database_url(self) -> str:
        """
        Async SQLAlchemy connection string.
            
        Useful if the project later migrates to SQLAlchemy AsyncSession using asyncpg.
        """
        return self.DATABASE_URL.replace(
            "postgresql+psycopg2://",
            "postgresql+asyncpg://"
        )
        
@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance.
    
    Using lru_cache ensures the configuration is loaded only once during application startup.
    """
    return Settings()

settings = get_settings()