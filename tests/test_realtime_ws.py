import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_websocket_connection():
    with client.websocket_connect("/ws/test_user") as websocket:
        # send ping to keep alive loop running
        websocket.send_text("ping")

        # If no exception → connection successful
        assert True
