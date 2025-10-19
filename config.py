from pydantic_settings import BaseSettings
from pydantic import Field
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseSettings):
    MODEL_NAME: str = Field(
        default=os.getenv("MODEL_NAME", "all-MiniLM-L6-v2"),
        validation_alias="MODEL_NAME",
    )
    MODEL_API_KEY: str = Field(
        default=os.getenv("MODEL_API_KEY", "your_model_api_key_here"),
        validation_alias="MODEL_API_KEY",
    )
    MODEL_BASE_URL: str = Field(
        default=os.getenv("MODEL_BASE_URL", "https://api.yourmodelprovider.com"),
        validation_alias="MODEL_BASE_URL",
    )


def get_settings() -> Settings:
    return Settings()


settings = get_settings()
