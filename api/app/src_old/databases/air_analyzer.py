from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings

# 1. Двигатель - подключение к БД (плита)
engine = create_engine(
    url=settings.DATABASE_URL_psycopg,
    echo=True,
    pool_size=5,
    max_overflow=10,
)

# 2. Основа для ORM (стол для готовки)
Base = declarative_base()

# 3. Метаданные для Core (полки для хранения)
metadata = MetaData()

# 4. Сессия для работы (наш повар)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Функция чтобы получать сессию когда нужно
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




"""from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import sessionmaker, Session
#from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, text, URL
from config import settings

#async_engine = create_async_engine()

engine = create_engine(
    url=settings.DATABASE_URL_psycopg,
    echo=True,
    pool_size=5,
    max_overflow=10,
)"""