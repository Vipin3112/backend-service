from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):

    app_name: str = "Backend Service"
    app_version: str = "1.0.0"

    default_page_size: int = 10
    max_page_size: int = 100

    seed_data_count: int = 50


    model_config = ConfigDict(
        env_file=".env"
    )


settings = Settings()