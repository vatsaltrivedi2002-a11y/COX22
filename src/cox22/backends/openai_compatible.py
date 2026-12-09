"""Adapter for vLLM, SGLang, and other OpenAI-compatible inference servers."""

from __future__ import annotations

from typing import Any

import httpx

from cox22.backends.base import BackendError


class OpenAICompatibleBackend:
    def __init__(
        self,
        base_url: str,
        api_key: str | None = None,
        timeout_seconds: float = 60.0,
    ) -> None:
        headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            headers=headers,
            timeout=timeout_seconds,
        )

    async def list_models(self) -> dict[str, Any]:
        return await self._request("GET", "models")

    async def chat_completions(self, payload: dict[str, Any]) -> dict[str, Any]:
        return await self._request("POST", "chat/completions", json=payload)

    async def _request(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]:
        try:
            response = await self._client.request(method, path, **kwargs)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as exc:
            # Do not leak upstream response bodies or credentials to API clients.
            raise BackendError(
                f"Inference backend returned HTTP {exc.response.status_code}."
            ) from exc
        except (httpx.RequestError, ValueError) as exc:
            raise BackendError("Could not communicate with the inference backend.") from exc

    async def close(self) -> None:
        await self._client.aclose()
