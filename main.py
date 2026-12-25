from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
app = FastAPI()

# Request Model
class TaskCreate(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    description: Optional[str] = Field(default="this is the default description", max_length=500)
    priority: Literal["low", "medium", "high"] = Field(default="medium")
    completed: bool

# Response Model
class TaskOutput(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    priority: str


#todo list app
tasks=[]
next_id = 1

# PATH parameters
@app.get("/tasks/{task_id}", response_model=TaskOutput)
def read_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"error": "Task not found"}

# QUERY parameters
@app.get("/tasks")
def list_tasks(completed: Optional[bool] = None, priority: Optional[str] = None):
    result = tasks
    if completed is not None:
        result =[t for t in result if t["completed"] == completed]
    if priority is not None:
        result =[t for t in result if t["priority"] == priority]
    return result

# POST
@app.post('/task', response_model=TaskOutput)
def create_task(task: TaskCreate):
    global next_id
    new_task = {**task.model_dump(), "id": next_id, "private_notes":"This is a private note"}
    tasks.append(new_task)
    next_id +=1
    return new_task


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    for t in tasks:
        if t["id"] == task_id:
            t.update(task.model_dump())
        return t
    return {"error": "not found"}