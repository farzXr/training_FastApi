from databases.air_analyzer import Base, engine

def init_tables():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
