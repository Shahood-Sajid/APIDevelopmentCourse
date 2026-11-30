from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str


@app.post("/createposts")
def create_post(post:Post):
    title = post.title
    content = post.content
    return {"title":title,"content":content}