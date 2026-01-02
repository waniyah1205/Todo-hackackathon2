from fastapi import FastAPI, HTTPException, Path
from typing import List
from sqlmodel import select
from database import create_db_and_tables, get_session
from models import Task, TaskCreate, TaskRead, TaskUpdate
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo API - Phase 2")

# Allow local frontend access during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/api/tasks", response_model=TaskRead, status_code=201)
def create_task(task_in: TaskCreate):
    # Title validation happens via pydantic/SQLModel (min_length/max_length)
    with get_session() as session:
        task = Task(**task_in.dict())
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.get("/api/tasks", response_model=List[TaskRead])
def list_tasks():
    with get_session() as session:
        tasks = session.exec(select(Task).order_by(Task.id)).all()
        return tasks

@app.get("/api/tasks/{task_id}", response_model=TaskRead)
def get_task(task_id: int = Path(..., ge=1)):
    with get_session() as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

@app.put("/api/tasks/{task_id}", response_model=TaskRead)
def update_task(task_id: int, task_in: TaskCreate):
    with get_session() as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        task.title = task_in.title
        task.description = task_in.description
        task.updated_at = task.updated_at = task.updated_at = task.updated_at  # keep type consistent
        # update timestamp explicitly
        from datetime import datetime
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.patch("/api/tasks/{task_id}/toggle", response_model=TaskRead)
def toggle_task(task_id: int):
    with get_session() as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        task.completed = not task.completed
        from datetime import datetime
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    with get_session() as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        session.delete(task)
        session.commit()
        return None
