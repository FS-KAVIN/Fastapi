from fastapi import APIRouter
from schemas.task import Task,TaskRespone

router=APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("/",response_model=TaskRespone,status_code=201)
def create_tasks(task:Task):
    return {
        "id":1,
        "title":task.title,
        "description":task.description,
        "priority":task.priority,
        "completed":task.completed
    }

@router.get("/")
def create_tasks():
    return {"message":"tasks "}

@router.get("/tasks_query")
def get_tasks(skip:int=0,limit:int=0): #Query parameter
    return {"skip":skip,
            "limit":limit}

@router.get("/{task_id}")
def get_task_by_id(task_id:int):
    return {"message":task_id}


@router.put("/")
def update_tasks():
    return {"message":"task updated"}

@router.delete("/")
def delete_tasks():
    return {"message":"task deleted"}