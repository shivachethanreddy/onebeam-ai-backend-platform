from uuid import uuid4
from app.entities.models import Task
from app.core.logger import logger

# Simulated NoSQL DB
tasks_db: dict[str, Task] = {}


def create_task(title: str, due_date, owner_id: str) -> Task:
    task = Task(
        id=str(uuid4()),
        title=title,
        dueDate=due_date,
        status="open",
        ownerId=owner_id
    )
    tasks_db[task.id] = task
    logger.info(f"Task created: {task.id}")
    return task


def get_task(task_id: str):
    return tasks_db.get(task_id)


def get_tasks_by_owner(owner_id: str):
    return [t for t in tasks_db.values() if t.ownerId == owner_id]


def update_task(task_id: str, updates: dict):
    task = tasks_db.get(task_id)
    if not task:
        return None

    updated_data = task.dict()
    updated_data.update(updates)

    updated_task = Task(**updated_data)
    tasks_db[task_id] = updated_task
    logger.info(f"Task updated: {task_id}")
    return updated_task
