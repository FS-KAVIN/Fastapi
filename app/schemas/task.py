from pydantic import BaseModel,Field,ConfigDict

class TaskCreate(BaseModel):
    title:str = Field(min_length=3,max_length=100)
    description:str|None
    priority:int=Field(default=None,ge=1,le=5)
    completed:bool|None=None

class TaskUpdate(BaseModel):
    title:str|None = Field(min_length=3,max_length=100)
    description:str|None
    priority:int|None=Field(default=None,ge=1,le=5)
    completed:bool|None=None


class TaskRespone(BaseModel):
    id:int
    title:str
    description:str|None
    priority:int
    completed:bool
    model_config=ConfigDict(from_attributes=True)