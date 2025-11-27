from pydantic import BaseModel, Field

class Post(BaseModel):
    id: int

class PostCreate(BaseModel):
    title: str
    content: str