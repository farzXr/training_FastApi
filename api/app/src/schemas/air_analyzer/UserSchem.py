from pydantic import BaseModel, Field


class UserBase(BaseModel):
    id: int


class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(...)  # Используем EmailStr для валидации


class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True  # Для совместимости с ORM