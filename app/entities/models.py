from pydantic import BaseModel
from typing import Literal, Optional
from datetime import datetime


# Database model
class Task(BaseModel):
    id: str
    title: str
    dueDate: datetime
    status: Literal["open", "urgent", "done"]
    ownerId: str


# Request models
class TaskCreate(BaseModel):
    title: str
    dueDate: datetime


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[Literal["open", "urgent", "done"]] = None
