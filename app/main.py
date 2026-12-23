from fastapi import FastAPI
from typing import Optional
from app.database import Base,engine
from app.routers.task import router as taskrouter
from app.model import task
Base.metadata.create_all(bind=engine)

app=FastAPI(title="Task Management API",description="Understanding backend fastapi endpoints")
app.include_router(taskrouter)

@app.get("/")
def home(keyword:str|None=None): #data validation
    task="learn fastapi"
    return {
        "message":keyword,
        "task":task
    }


