from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List
from app.core.logger import logger

router = APIRouter()

# user_id -> list of active websocket connections
connections: Dict[str, List[WebSocket]] = {}


async def connect_user(user_id: str, websocket: WebSocket):
    await websocket.accept()

    if user_id not in connections:
        connections[user_id] = []

    connections[user_id].append(websocket)
    logger.info(f"WebSocket connected for user {user_id}")


def disconnect_user(user_id: str, websocket: WebSocket):
    connections[user_id].remove(websocket)
    logger.info(f"WebSocket disconnected for user {user_id}")


async def send_event_to_user(user_id: str, event: dict):
    """Send realtime event to all active connections of a user."""
    if user_id not in connections:
        return

    for ws in connections[user_id]:
        await ws.send_json(event)


# 🌐 WebSocket endpoint
@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    await connect_user(user_id, websocket)

    try:
        while True:
            # Keep connection alive (we don't need messages)
            await websocket.receive_text()
    except WebSocketDisconnect:
        disconnect_user(user_id, websocket)
