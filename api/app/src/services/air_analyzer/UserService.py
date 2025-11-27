from sqlalchemy import select
from core.air_analyzer.UserCore import UserCore
from schemas.air_analyzer.UserSchem import UserCreate
from models.air_analyzer import UserORM

class UserService:
    def __init__(self, db):
        self.repository = UserCore(db)

    def register(self, data: UserCreate)->UserORM:

        user = self.repository.create(data)
        return user