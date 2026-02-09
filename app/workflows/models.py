from pydantic import BaseModel
from typing import Literal, List, Dict, Any
from uuid import uuid4


class Workflow(BaseModel):
    id: str
    name: str
    trigger: str
    status: Literal["draft", "active"]
    createdBy: str


class WorkflowStep(BaseModel):
    id: str
    workflowId: str
    type: Literal["ai", "action"]
    config: Dict[str, Any]
    order: int


# Request model for builder chat
class WorkflowPrompt(BaseModel):
    prompt: str
    discussionMode: bool = True
