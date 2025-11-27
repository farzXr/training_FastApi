from fastapi import FastAPI, HTTPException, Path, Query, Body
from typing import Optional, Dict, List, Annotated
import uvicorn
from pydantic import BaseModel, Field
from endpoints import router as endpoints_router

app = FastAPI(
    title="My API",
    description="Описание моего API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(endpoints_router)

class User(BaseModel):
    id: int
    username: str
    age: int

class Post(BaseModel):
    id: int
    title: str
    content: str
    author: User

class CreatePost(BaseModel):
    title: str
    content: str
    author_id: int

class CreateUser(BaseModel):
    username: Annotated[str, Field(..., title='Имя пользователя', min_length=3, max_length=20)]
    age: Annotated[int, Field(..., title='Возраст пользователя', ge=3, le=20)]


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/predict")
async def predict(text: str):
    return {"text": text}

users = [
    {'id': 1, 'username': 'user1', 'age': 2},
    {'id': 2, 'username': 'user2', 'age': 3},
    {'id': 3, 'username': 'user3', 'age': 4},
]

posts = [
    {'id': 1, 'title': 'News 1', 'content': '111', 'author': users[0]},
    {'id': 2, 'title': 'News 2', 'content': '222', 'author': users[1]},
    {'id': 3, 'title': 'News 3', 'content': '333', 'author': users[2]},
]


@app.get("/items")
async def items() -> List[Post]:
    return [Post(**post) for post in posts]

@app.get("/items/{id}")
async def items(id: Annotated[int, Path(..., title='Id поста', ge=0, le=len(posts))]) -> Post:
    for post in posts:
        if post['id'] == id:
            return Post(**post)

    raise HTTPException(status_code=404, detail="Post not found")

@app.get("/search")
async def search(title: Annotated[Optional[str], Query(..., title='Название поста', min_length=2, max_length=10)] = None) -> Dict[str, Optional[Post]]:
    if title:
        for post in posts:
            if post['title'] == title:
                return {"data": Post(**post)}
        raise HTTPException(status_code=404, detail="Post not found")
    else:
        return {"data": None}

@app.post("/items/add")
async def add_item(post: CreatePost) -> Post:
    author = next((user for user in users if user["id"] == post.author_id), None)
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    new_post_id = len(posts) + 1
    new_post =  {'id': new_post_id, 'title': post.title, 'content': post.content, 'author': author}
    posts.append(new_post)
    return Post(**new_post)

@app.post("/user/add")
async def add_user(user: Annotated[CreateUser, Body(..., example={
    "username" : "User123",
    "age": 28,
})]) -> User:
    new_user_id = len(users) + 1
    new_user = {'id': new_user_id, 'username': user.username, 'age': user.age}
    users.append(new_user)
    return User(**new_user)



if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=80, reload=True)