from sqlalchemy import text, insert, values
from models.workers import metadata_obj, worker_table
from databases.air_analyzer import engine








"""
def create_tables():
    engine.echo = False
    metadata_obj.drop_all(engine)
    metadata_obj.create_all(engine)

def select123():
    with engine.connect() as conn:
        res = conn.execute(text("select 1,2,3"))
        print(f"{res.all()}")
        conn.commit()

def importdata():
    engine.echo = True
    with engine.connect() as conn:
        stmt = "INSERT INTO workers (username) VALUES ('Bobr'), ('Volk');"
        conn.execute(text(stmt))
        conn.commit()

def importdata2():
    engine.echo = True
    with engine.connect() as conn:
        stmt = insert(worker_table).values(
            [
                {"username": "Bobr2"},
                {"username": "Volk2"},
            ]
        )
        conn.execute(stmt)
        conn.commit()"""
