from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_name: str = "gemini-2.5-flash"
    temperature: float = 0.3
    gemini_api_key: str
    max_tokens: int = 2048

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()