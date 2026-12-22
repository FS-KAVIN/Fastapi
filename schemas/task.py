from pydantic import BaseModel

class Task(BaseModel):
    title:str
    description:str
    priority:int
    completed:bool

class TaskRespone(BaseModel):
    id:int
    title:str
    description:str
    priority:int
    completed:bool