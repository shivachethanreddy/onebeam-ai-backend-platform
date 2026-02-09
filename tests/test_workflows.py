import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

AUTH_HEADER = {"Authorization": "Bearer testtoken"}


@pytest.mark.asyncio
async def test_builder_discussion_mode():
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post(
            "/workflows/builder",
            headers=AUTH_HEADER,
            json={
                "prompt": "When tasks overdue mark as done",
                "discussionMode": True
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "discussion"
    assert "preview" in data


@pytest.mark.asyncio
async def test_builder_apply_mode():
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post(
            "/workflows/builder",
            headers=AUTH_HEADER,
            json={
                "prompt": "When tasks overdue mark as done",
                "discussionMode": False
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "applied"
    assert "workflowId" in data


@pytest.mark.asyncio
async def test_run_workflow():
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        create = await ac.post(
            "/workflows/builder",
            headers=AUTH_HEADER,
            json={
                "prompt": "When tasks overdue mark as done",
                "discussionMode": False
            },
        )

        workflow_id = create.json()["workflowId"]

        run = await ac.post(
            f"/workflows/run/{workflow_id}",
            headers=AUTH_HEADER,
        )

    assert run.status_code == 200
    assert run.json()["status"] == "workflow executed"
