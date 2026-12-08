import pytest
from fastapi.testclient import TestClient

from app.main import app, build_service


class FakeProvider:
    model_name = "test-fake-model"

    async def summarize(self, text: str):
        from app.schemas import GeneratedSummary
        return GeneratedSummary(
            summary="This is a deterministic test summary of the supplied study material.",
            key_points=["First checked point", "Second checked point", "Third checked point"],
        )


@pytest.fixture
def client(tmp_path):
    app.state.service = build_service(str(tmp_path / "test.db"), FakeProvider())
    with TestClient(app) as test_client:
        # Lifespan initializes the production service, so restore the fake after startup.
        app.state.service = build_service(str(tmp_path / "test.db"), FakeProvider())
        yield test_client
