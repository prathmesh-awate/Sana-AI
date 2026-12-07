from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_env: str = "dev"
    llm_api_key: str = ""
    llm_model: str = ""
    database_url: str = ""
    log_level: str = "INFO"

    model_config = {"env_file": ".env"}

settings = Settings()