from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from databases.air_analyzer import Base

# ORM модель - как готовое блюдо
class User(Base):
    __tablename__ = 'users'  # название таблицы в БД

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)

    # Связь с постами (магия ORM)
    posts = relationship("Post", back_populates="user")


