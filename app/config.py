from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    # LangFuse tracing
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_host: str = "https://cloud.langfuse.com"

    # Database (calendar persistence)
    database_url: str = "sqlite+aiosqlite:///calendar.db"

    # Server (used for streamable-http transport)
    server_host: str = "0.0.0.0"
    server_port: int = 8000


settings = Settings()
