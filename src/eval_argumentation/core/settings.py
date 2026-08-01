from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    model: str = "gpt-4"
    temperature: float = 0.7
    max_tokens: int = 1000
    top_p: float = 1.0
    frequency_penalty: float = 0.0
    presence_penalty: float = 0.0

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# singleton reference to the settings
settings = Settings()
