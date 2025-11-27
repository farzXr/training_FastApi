from fastapi import APIRouter
from core.air_analyzer.create import init_tables

router = APIRouter()

@router.post("/schema")
async def create_tables():
    try:
        init_tables()
    except Exception as e:
        return e
    return {"status": "ok"}

