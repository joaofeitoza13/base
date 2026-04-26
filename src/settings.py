from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env', env_file_encoding='utf-8'
    )

    DATABASE_URL: str = Field(init=False)

    REDIS_HOST: str = Field(init=False)
    REDIS_PORT: int = Field(init=False)
    REDIS_DB: str = Field(init=False)
    REDIS_PASSWORD: str = Field(init=False)
    REDIS_DECODE_RESPONSES: bool = Field(init=False)

    SECRET_KEY: str = Field(init=False)
    ALGORITHM: str = Field(init=False)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(init=False)
