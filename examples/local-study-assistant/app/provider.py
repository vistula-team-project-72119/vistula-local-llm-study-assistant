"""Ollama HTTP adapter and a small provider interface for deterministic tests."""

from typing import Protocol

import httpx

from app.errors import InvalidModelResponse, RuntimeTimedOut, RuntimeUnavailable
from app.schemas import GeneratedSummary


SYSTEM_PROMPT = """You are a careful study assistant. Summarize only the supplied study material.
Do not add facts that are not present in the text. Return valid JSON with exactly these fields:
{\"summary\": \"concise summary\", \"key_points\": [\"point 1\", \"point 2\", \"point 3\"]}
Use 3 to 8 meaningful key points. Write in the same language as the supplied text."""


class ModelProvider(Protocol):
    model_name: str

    async def summarize(self, text: str) -> GeneratedSummary: ...


class OllamaProvider:
    def __init__(self, base_url: str, model_name: str, timeout_seconds: float):
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds

    async def summarize(self, text: str) -> GeneratedSummary:
        payload = {
            "model": self.model_name,
            "stream": False,
            "format": "json",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": text},
            ],
            "options": {"temperature": 0.2},
        }
        try:
            async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
                response = await client.post(f"{self.base_url}/api/chat", json=payload)
                response.raise_for_status()
        except httpx.TimeoutException as exc:
            raise RuntimeTimedOut from exc
        except httpx.ConnectError as exc:
            raise RuntimeUnavailable from exc
        except httpx.HTTPStatusError as exc:
            # Ollama returns an error when the requested model is missing or cannot load.
            if exc.response.status_code >= 500 or exc.response.status_code == 404:
                raise RuntimeUnavailable from exc
            raise InvalidModelResponse from exc
        except httpx.RequestError as exc:
            raise RuntimeUnavailable from exc

        try:
            content = response.json()["message"]["content"]
            return GeneratedSummary.model_validate_json(content)
        except (KeyError, TypeError, ValueError) as exc:
            raise InvalidModelResponse from exc
