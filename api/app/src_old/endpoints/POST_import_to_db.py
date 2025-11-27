from fastapi import APIRouter
from core.query import importdata, importdata2

router = APIRouter()

@router.post("/import_to_db")
async def import_data():
    importdata()
    return {"message": "success"}

@router.post("/import_to_db2")
async def import_data2():
    importdata2()
    return {"message": "success"}