from app.core.logger import logger


def generate_workflow_from_prompt(prompt: str):
    """
    Mock LLM that converts text → workflow definition.
    This simulates Base44 Builder Chat behaviour.
    """

    logger.info(f"AI parsing prompt: {prompt}")

    # Simple rule-based mock
    if "overdue" in prompt.lower():
        return {
            "name": "Overdue Task Handler",
            "trigger": "task.overdue",
            "steps": [
                {
                    "type": "action",
                    "config": {
                        "action": "update_task_status",
                        "status": "urgent"
                    }
                }
            ]
        }

    return {
        "name": "Generic Workflow",
        "trigger": "manual",
        "steps": []
    }
