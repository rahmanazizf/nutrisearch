from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    OPENAI_BASE_URL: str = "https://openrouter.ai/api/v1"
    TAVILY_API_KEY: str
    DATABASE_URL: str = "sqlite+aiosqlite:///./dev.db"

    model_config = SettingsConfigDict(env_file=".env")


setting = Settings()