from sqlalchemy import Column, String, Integer, MetaData, Table

metadata_obj = MetaData()

worker_table = Table(
    'workers',
    metadata_obj,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('username', String)
)