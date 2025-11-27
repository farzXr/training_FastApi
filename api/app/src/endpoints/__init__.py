from fastapi import APIRouter
from endpoints.air_analyzer.POST_user import router as POSTUserRouter
from endpoints.air_analyzer.POST_schema import router as POSTSchemasRouter

router = APIRouter()

router.include_router(POSTUserRouter)
router.include_router(POSTSchemasRouter)