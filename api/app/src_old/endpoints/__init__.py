from fastapi import APIRouter
from endpoints.POST_create_tables import router as create_tables_router
from endpoints.POST_import_to_db import router as import_to_db_router
router = APIRouter()
router.include_router(create_tables_router)
router.include_router(import_to_db_router)