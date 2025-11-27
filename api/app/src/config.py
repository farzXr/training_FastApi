from pydantic_settings import BaseSettings, SettingsConfigDict
import logging
import sys


class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    @property
    def DATABASE_URL_asyncpg(self):
        #DSN
        # postgresql+asyncpg://postgres:postgres@db:5432/air-analyzer
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def DATABASE_URL_psycopg(self):
        # postgresql+psycopg://postgres:postgres@db:5432/air-analyzer
        return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()



def config_logger(file: str) -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        #format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),  # Вывод в консоль
            logging.FileHandler(file)  # Запись в файл
        ]
    )

    return logging.getLogger()


