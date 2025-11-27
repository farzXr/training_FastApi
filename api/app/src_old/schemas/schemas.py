from pydantic import BaseModel, Field

class User(BaseModel):
    id: int

class UserCreate(BaseModel):
    username: str = Field(...)
    password: str = Field(...)
