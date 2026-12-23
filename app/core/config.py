from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_DATABASE_URL = "postgresql+psycopg://inventory:inventory@localhost:5432/inventory"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str | None = None
    environment: str = "development"

    @model_validator(mode="after")
    def validate_database_url(self):
        if self.database_url:
            return self
        if self.environment.lower() == "development":
            self.database_url = DEFAULT_DATABASE_URL
            return self
        raise ValueError("DATABASE_URL must be set outside development")


settings = Settings()
