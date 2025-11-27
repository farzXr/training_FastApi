from fastapi import APIRouter
from core.query import create_tables

router = APIRouter()

@router.post("/create_tables")
async def create():
    create_tables()
    return {"message": "success"}





