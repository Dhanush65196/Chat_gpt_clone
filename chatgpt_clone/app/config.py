from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application Configuration
    """

    # ==========================================
    # App Information
    # ==========================================

    APP_NAME: str = "ChatGPT Clone"

    APP_VERSION: str = "1.0.0"

    DEBUG: bool = True

    # ==========================================
    # OpenRouter
    # ==========================================

    OPENROUTER_API_KEY: str

    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"

    # ==========================================
    # Default Model
    # ==========================================

    MODEL: str = "openai/gpt-oss-20b"

    TEMPERATURE: float = 0.7

    MAX_TOKENS: int = 1024

    # ==========================================
    # Request Configuration
    # ==========================================

    REQUEST_TIMEOUT: int = 60

    # ==========================================
    # Environment File
    # ==========================================

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()