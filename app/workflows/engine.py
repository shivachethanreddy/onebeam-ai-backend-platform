import asyncio
from datetime import datetime

from app.entities.store import tasks_db, update_task
from app.workflows.store import get_workflow, get_steps
from app.core.logger import logger
from app.realtime.ws import send_event_to_user


# ⚙️ MAIN WORKFLOW RUNNER
async def run_workflow(workflow_id: str):
    """
    Executes workflow safely.
    Evaluates triggers → executes steps → emits realtime events.
    """

    workflow = get_workflow(workflow_id)
    if not workflow:
        raise Exception("Workflow not found")

    logger.info(f"Running workflow {workflow_id}")

    # Only support overdue trigger for demo
    if workflow.trigger == "task.overdue":
        overdue_tasks = [
            t for t in tasks_db.values()
            if t.dueDate < datetime.utcnow() and t.status != "done"
        ]

        steps = sorted(get_steps(workflow_id), key=lambda s: s.order)

        for task in overdue_tasks:
            for step in steps:
                await execute_step(step, task)

    return {"status": "workflow executed"}


# 🧩 EXECUTE INDIVIDUAL STEP
async def execute_step(step, task):
    """
    Executes a single workflow step and emits realtime event.
    """
    action = step.config.get("action")

    if action == "update_task_status":
        new_status = step.config.get("status")

        # Update via entity layer (important architecture rule)
        updated_task = update_task(task.id, {"status": new_status})

        logger.info(f"Task {task.id} marked as {new_status}")

        # 🔴 Emit realtime event to task owner
        await send_event_to_user(
            task.ownerId,
            {
                "type": "task.updated",
                "task": updated_task.dict()
            }
        )
