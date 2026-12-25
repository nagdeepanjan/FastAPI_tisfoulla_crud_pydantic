from fastapi import FastAPI, Body, HTTPException, status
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
    title: Optional[str]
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
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    # OR  return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": "Task not found"})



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
@app.post('/task', response_model=TaskOutput, status_code=status.HTTP_201_CREATED)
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
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
