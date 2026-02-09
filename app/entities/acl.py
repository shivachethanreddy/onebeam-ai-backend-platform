from fastapi import HTTPException
from app.entities.models import Task


def ensure_task_owner(task: Task, user_id: str):
    """Users can only access their own tasks."""
    if task.ownerId != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
