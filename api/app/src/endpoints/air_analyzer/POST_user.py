from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.air_analyzer.UserSchem import UserCreate, UserResponse
from services.air_analyzer.UserService import UserService
from databases.air_analyzer import get_db

router = APIRouter()

@router.post("/user", response_model=UserResponse)
async def create_user(data: UserCreate, db: Session = Depends(get_db)) -> UserResponse:
    service = UserService(db)
    result = service.register(data)
    return UserResponse.from_orm(result)