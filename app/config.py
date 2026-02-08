from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    CODE_LENGTH: int = 6
    BASE_URL: str = "http://localhost:8000"

    class Config:
        env_file = ".env"


settings = Settings()
