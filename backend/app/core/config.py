import json
from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = Field(
        default="postgresql://user:password@localhost:5432/foodstore",
        validation_alias="DATABASE_URL",
    )
    secret_key: str = Field(
        default="cambia-esto-por-una-clave-de-64-caracteres-minimo",
        validation_alias="SECRET_KEY",
    )
    access_token_expire_minutes: int = Field(
        default=30,
        validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES",
    )
    refresh_token_expire_days: int = Field(
        default=7,
        validation_alias="REFRESH_TOKEN_EXPIRE_DAYS",
    )
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173"],
        validation_alias="CORS_ORIGINS",
    )
    mp_access_token: str = Field(default="", validation_alias="MP_ACCESS_TOKEN")
    mp_public_key: str = Field(default="", validation_alias="MP_PUBLIC_KEY")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @staticmethod
    def _parse_cors_origins(value: object) -> list[str]:
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            try:
                parsed = json.loads(value)
                if isinstance(parsed, list):
                    return [str(origin) for origin in parsed]
            except json.JSONDecodeError:
                return [origin.strip() for origin in value.split(",") if origin.strip()]
        return ["http://localhost:5173"]

    def model_post_init(self, __context: object) -> None:
        self.cors_origins = self._parse_cors_origins(self.cors_origins)


@lru_cache
def get_settings() -> Settings:
    return Settings()
