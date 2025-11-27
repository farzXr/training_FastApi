from sqlalchemy.orm import Session
from sqlalchemy import select, text, func
from models.air_analyzer.UserORM import UserORM
from schemas.air_analyzer.UserSchem import UserCreate

class UserCore:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: UserCreate) -> UserORM:

        stmt = select(UserORM).where(UserORM.email == data.email)
        existing_user = self.db.scalar(stmt)

        if existing_user:
            raise ValueError("User with this email already exists")

        user = UserORM(name=data.name, email=data.email)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user




