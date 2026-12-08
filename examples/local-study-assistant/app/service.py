"""Application service: inference, validation and persistence."""

from app.database import SummaryRepository
from app.provider import ModelProvider
from app.schemas import SummaryResponse


class SummaryService:
    def __init__(self, provider: ModelProvider, repository: SummaryRepository):
        self.provider = provider
        self.repository = repository

    async def create_summary(self, text: str) -> SummaryResponse:
        generated = await self.provider.summarize(text)
        saved = self.repository.create(
            source_text=text,
            summary=generated.summary,
            key_points=generated.key_points,
            model=self.provider.model_name,
        )
        return SummaryResponse(**saved)

    def history(self, limit: int = 20) -> list[SummaryResponse]:
        return [SummaryResponse(**item) for item in self.repository.list(limit)]
