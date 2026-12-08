"""FastAPI entry point for the Local Study Assistant."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import SummaryRepository
from app.errors import InvalidModelResponse, RuntimeTimedOut, RuntimeUnavailable
from app.provider import OllamaProvider
from app.schemas import SummaryListResponse, SummaryRequest, SummaryResponse
from app.service import SummaryService

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("study_assistant")


def build_service(database_path: str | None = None, provider=None) -> SummaryService:
    repository = SummaryRepository(database_path or settings.database_path)
    repository.initialize()
    model_provider = provider or OllamaProvider(
        settings.ollama_base_url, settings.ollama_model, settings.ollama_timeout_seconds
    )
    return SummaryService(model_provider, repository)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Tests can inject a temporary service before TestClient starts the lifespan.
    if not getattr(app.state, "service", None):
        app.state.service = build_service()
    yield


app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", include_in_schema=False)
async def home():
    return FileResponse("app/static/index.html")


@app.get("/api/health")
async def health(request: Request):
    """Report API configuration. It does not generate a model response."""
    service: SummaryService = request.app.state.service
    return {"status": "ok", "model": service.provider.model_name}


@app.post("/api/summaries", response_model=SummaryResponse, status_code=201)
async def create_summary(payload: SummaryRequest, request: Request):
    if len(payload.text) > settings.max_input_chars:
        raise HTTPException(
            status_code=422,
            detail=f"Text is too long. Maximum length is {settings.max_input_chars} characters.",
        )
    service: SummaryService = request.app.state.service
    try:
        return await service.create_summary(payload.text)
    except RuntimeUnavailable:
        logger.warning("model_runtime_unavailable")
        raise HTTPException(status_code=503, detail="Local model runtime is unavailable or model is not loaded.")
    except RuntimeTimedOut:
        logger.warning("model_request_timed_out")
        raise HTTPException(status_code=504, detail="The model took too long to respond. Try again with shorter text.")
    except InvalidModelResponse:
        logger.warning("model_response_invalid")
        raise HTTPException(status_code=502, detail="The model returned an invalid response. Please retry.")


@app.get("/api/summaries", response_model=SummaryListResponse)
async def list_summaries(
    request: Request,
    limit: int = Query(default=20, ge=1, le=100),
):
    service: SummaryService = request.app.state.service
    return {"items": service.history(limit), "limit": limit}
