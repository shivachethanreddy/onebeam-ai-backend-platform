from uuid import uuid4
from app.workflows.models import Workflow, WorkflowStep
from app.core.logger import logger

workflows_db: dict[str, Workflow] = {}
workflow_steps_db: dict[str, WorkflowStep] = {}


def create_workflow(name: str, trigger: str, user_id: str):
    wf = Workflow(
        id=str(uuid4()),
        name=name,
        trigger=trigger,
        status="draft",
        createdBy=user_id
    )
    workflows_db[wf.id] = wf
    logger.info(f"Workflow created: {wf.id}")
    return wf


def create_workflow_step(workflow_id: str, step_type: str, config: dict, order: int):
    step = WorkflowStep(
        id=str(uuid4()),
        workflowId=workflow_id,
        type=step_type,
        config=config,
        order=order
    )
    workflow_steps_db[step.id] = step
    logger.info(f"Workflow step created: {step.id}")
    return step


def get_workflow(workflow_id: str):
    return workflows_db.get(workflow_id)


def get_steps(workflow_id: str):
    return [s for s in workflow_steps_db.values() if s.workflowId == workflow_id]
