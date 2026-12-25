from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
app = FastAPI()

class TaskCreate(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    description: Optional[str] = Field(default="this is the default description", max_length=500)
    priority: Literal["low", "medium", "high"] = Field(default="medium")
    completed: bool


#todo list app
tasks=[]
next_id = 1

# DEMO path parameters
@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"error": "Task not found"}

# DEMO query parameters


@app.post('/task')
def create_task(task: TaskCreate):
    global next_id

    new_task = {**task.model_dump(), "id": next_id}
    tasks.append(new_task)
    next_id +=1
    return new_task
