from databases.air_analyzer import Base
import models.air_analyzer.UserORM as UserORM
import models.air_analyzer.PostORM as PostORM

# Функция для создания таблиц
def create_tables():
    Base.metadata.create_all(bind=engine)