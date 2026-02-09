import pytest
from app.main import app
from app.auth.dependencies import get_current_user


class FakeUser:
    def __init__(self):
        self.id = "test_user"


# 🔐 Override auth dependency for ALL tests
@pytest.fixture(autouse=True)
def override_auth():
    async def fake_get_current_user():
        return FakeUser()

    app.dependency_overrides[get_current_user] = fake_get_current_user
    yield
    app.dependency_overrides.clear()
