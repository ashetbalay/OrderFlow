from pydantic_settings import BaseSettings
from sqlalchemy import URL


class Settings(BaseSettings):
    app_name: str
    app_version: str
    app_description: str
    db_user: str
    db_password: str
    db_name: str
    db_host: str
    db_port: int

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
        )


settings = Settings()
