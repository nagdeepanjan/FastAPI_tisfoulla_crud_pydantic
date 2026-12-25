from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
app = FastAPI()

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(default="this is the default description", max_length=500)
    priority: Literal["low", "medium", "high"] = Field(default="medium")
    completed: bool


#todo list app
tasks=[]

@app.post('/task')
def create_task(task: TaskCreate):
    tasks.append(task)
    return task
