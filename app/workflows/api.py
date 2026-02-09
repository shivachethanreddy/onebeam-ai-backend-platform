from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer

from app.auth.dependencies import get_current_user
from app.workflows.models import WorkflowPrompt
from app.workflows.store import create_workflow, create_workflow_step
from app.agent.runtime import generate_workflow_from_prompt
from app.workflows.engine import run_workflow

# 🔐 Router-level security (Swagger lock + real auth)
security = HTTPBearer()

router = APIRouter(
    dependencies=[Depends(security)]
)

# 🧠 AI BUILDER CHAT
@router.post("/builder")
def builder_chat(
    data: WorkflowPrompt,
    user=Depends(get_current_user)
):
    """
    Converts natural language → workflow preview or creation.
    Implements Discussion vs Apply safety model.
    """

    # 1️⃣ AI generates workflow definition (mock LLM)
    ai_output = generate_workflow_from_prompt(data.prompt)

    # 2️⃣ Discussion mode → Preview only (NO DB writes)
    if data.discussionMode:
        return {
            "mode": "discussion",
            "preview": ai_output
        }

    # 3️⃣ Apply mode → Persist workflow safely
    workflow = create_workflow(
        ai_output["name"],
        ai_output["trigger"],
        user.id
    )

    # Save workflow steps
    for i, step in enumerate(ai_output["steps"]):
        create_workflow_step(
            workflow.id,
            step["type"],
            step["config"],
            i
        )

    return {
        "mode": "applied",
        "workflowId": workflow.id
    }


# ⚙️ WORKFLOW EXECUTION ENGINE ENDPOINT (ASYNC)
@router.post("/run/{workflow_id}")
async def run_workflow_api(
    workflow_id: str,
    user=Depends(get_current_user)
):
    """
    Executes a saved workflow.
    Simulates automation engine of Base44.
    Emits realtime WebSocket events when tasks update.
    """
    return await run_workflow(workflow_id)
