from typing import List, Optional, Union
from pydantic import AnyHttpUrl, PostgresDsn, RedisDsn, field_validator, validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    PROJECT_NAME: str = "LLM Stack API"
    API_V1_STR: str = "/api/v1"
    
    # CORS
    # CORS
    # BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = [
    #     url.strip() for url in os.getenv("CORS_ORIGINS", "").split(",") if url.strip()
    # ]

    BACKEND_CORS_ORIGINS: list[AnyHttpUrl] = os.getenv("CORS_ORIGINS").split(",")


    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def parse_origins(cls, v):
        if isinstance(v, str):
            return [o.strip() for o in v.split(",") if o.strip()]
        if isinstance(v, (list, tuple)):
            return v
        raise ValueError("Invalid BACKEND_CORS_ORIGINS format")

    @property
    def cors_origins(self) -> list[str]:
        # Strip trailing slash so it matches the browser Origin header exactly
        return [str(o).rstrip("/") for o in self.BACKEND_CORS_ORIGINS]

    # Database
    DATABASE_URL: PostgresDsn
    
    # Redis
    REDIS_URL: RedisDsn
    
    # WorkOS
    WORKOS_API_KEY: Optional[str] = os.getenv("WORKOS_API_KEY")
    WORKOS_CLIENT_ID: Optional[str] = os.getenv("WORKOS_CLIENT_ID")
    
    # AI APIs
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY: Optional[str] = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

settings = Settings()
