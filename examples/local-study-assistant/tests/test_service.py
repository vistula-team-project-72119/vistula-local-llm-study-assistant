import pytest

from app.database import SummaryRepository
from app.errors import InvalidModelResponse, RuntimeTimedOut, RuntimeUnavailable
from app.schemas import GeneratedSummary
from app.service import SummaryService


class FakeProvider:
    model_name = "fake-model"

    async def summarize(self, text):
        return GeneratedSummary(
            summary="A short validated summary of the important study material.",
            key_points=["Concept A", "Concept B", "Concept C"],
        )


class FailingProvider:
    model_name = "failing-model"

    def __init__(self, error): self.error = error

    async def summarize(self, text): raise self.error


@pytest.mark.asyncio
async def test_service_persists_provider_result(tmp_path):
    repo = SummaryRepository(str(tmp_path / "service.db")); repo.initialize()
    service = SummaryService(FakeProvider(), repo)
    result = await service.create_summary("Study source material with enough detail for a summary.")
    assert result.id == 1
    assert result.model == "fake-model"
    assert service.history()[0].summary == result.summary


@pytest.mark.parametrize("error", [RuntimeUnavailable(), RuntimeTimedOut(), InvalidModelResponse()])
@pytest.mark.asyncio
async def test_provider_errors_are_not_saved(tmp_path, error):
    repo = SummaryRepository(str(tmp_path / "failure.db")); repo.initialize()
    service = SummaryService(FailingProvider(error), repo)
    with pytest.raises(type(error)):
        await service.create_summary("Study source material with enough detail for a summary.")
    assert service.history() == []
