from fastapi import Depends, FastAPI, Query
from sqlalchemy.orm import Session
from taskforge.schemas import TaskCreate, TaskOut
from taskforge.models import Task
from taskforge.db import get_db
from .schemas import TaskCreate, TaskOut
from .db import engine, get_db, Base
from typing import List, Optional


Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaskForge API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks", response_model=List[TaskOut])
def list_tasks(
    db: Session = Depends(get_db),
    completed: Optional[bool] = Query(default=None, description="Filtra tasks por status")
):
    query = db.query(Task)

    if completed is True:
        query = query.filter(Task.completed == True)
    elif completed is False:
        query = query.filter(Task.completed == False)

    return query.order_by(Task.id.desc()).all()

@app.post("/tasks", response_model=TaskOut, status_code=201)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    print("DEBUG payload.due_date =", payload.due_date, type(payload.due_date))
    task = Task(
        title=payload.title,
        description=payload.description,
        completed=False,
        due_date=payload.due_date,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    print("DEBUG task.due_date after refresh =", task.due_date, type(task.due_date))
    return task

@app.patch("/tasks/{task_id}/complete", response_model=TaskOut)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.completed = True
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@app.patch("/tasks/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int = Path(..., ge=1),
    payload: TaskUpdate = ...,
    db: Session = Depends(get_db),
):
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    data = payload.model_dump(exclude_unset=True)  # só os campos enviados
    for k, v in data.items():
        setattr(task, k, v)

    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return
