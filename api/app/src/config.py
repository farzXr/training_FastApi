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
    # Создаем кастомный форматтер для extra-полей
    class CustomFormatter(logging.Formatter):
        def format(self, record):
            # Базовое сообщение
            result = super().format(record)

            # Добавляем extra-поля если они есть
            if hasattr(record, 'method'):
                extra_data = " - ".join([f"{key}={getattr(record, key)}"
                                         for key in ['method', 'endpoint', 'status', 'duration', 'user_agent']
                                         if hasattr(record, key)])
                if extra_data:
                    result += f" | {extra_data}"

            return result

    # Форматтер с датой и временем
    formatter = CustomFormatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Обработчики
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(file)
    file_handler.setFormatter(formatter)

    # Настройка логгера
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.handlers = []  # Очищаем старые обработчики
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


