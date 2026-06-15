from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    ANTHROPIC_API_KEY: str
    LLM_MODEL: str = "claude-opus-4-8"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
