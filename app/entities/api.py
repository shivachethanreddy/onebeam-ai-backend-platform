from fastapi import APIRouter, Depends, HTTPException
from app.auth.dependencies import get_current_user


from app.entities.models import TaskCreate, TaskUpdate
from app.entities.store import (
    create_task,
    get_tasks_by_owner,
    get_task,
    update_task
)
from app.entities.acl import ensure_task_owner

router = APIRouter()


@router.post("/tasks")
def create_task_api(data: TaskCreate, user=Depends(get_current_user)):
    return create_task(data.title, data.dueDate, user.id)


@router.get("/tasks")
def list_tasks(user=Depends(get_current_user)):
    return get_tasks_by_owner(user.id)


@router.patch("/tasks/{task_id}")
def update_task_api(task_id: str, data: TaskUpdate, user=Depends(get_current_user)):
    task = get_task(task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    ensure_task_owner(task, user.id)

    updates = data.dict(exclude_none=True)
    return update_task(task_id, updates)
