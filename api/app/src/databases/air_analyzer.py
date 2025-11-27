# database.py - это наша "кухня"
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings

# 1. Двигатель - подключение к БД (плита)
engine = create_engine(
    url=settings.DATABASE_URL_psycopg,
    echo=True,
    future=True,
    pool_size=5,
    max_overflow=10,
)  # или postgresql://...

# 2. Основа для ORM (стол для готовки)
Base = declarative_base()

# 3. Метаданные для Core (полки для хранения)
metadata = Base.metadata

# 4. Сессия для работы (наш повар)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

# Функция чтобы получать сессию когда нужно
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()