from fastapi import FastAPI
from typing import Optional
from routers.task import router as taskrouter


app=FastAPI()
app.include_router(taskrouter)

@app.get("/")
def home(keyword:str|None=None): #data validation
    task="learn fastapi"
    return {
        "message":keyword,
        "task":task
    }


