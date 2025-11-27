from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from databases.air_analyzer import Base

class Post(Base):
    __tablename__ = 'posts'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200))
    content = Column(String(1000))
    user_id = Column(Integer, ForeignKey('users.id'))

    user = relationshear("User", back_populates="posts")
