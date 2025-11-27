from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship,  Mapped, mapped_column
from databases.air_analyzer import Base
from typing import List

class UserORM(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)

    # Связи с типизацией
    """posts: Mapped[List["PostORM"]] = relationship(back_populates="user")"""