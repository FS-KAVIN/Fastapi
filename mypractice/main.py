from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

class Task(BaseModel):
    id:int
    name:str
    department:str

app=FastAPI()

@app.put("/tasks")
def get_student(task:Task):
    return {
        "message":"task created"
    }