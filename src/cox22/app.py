"""FastAPI application factory for the COX22 gateway."""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from cox22 import __version__
from cox22.backends.base import BackendError, InferenceBackend
from cox22.backends.mock import MockBackend
from cox22.backends.openai_compatible import OpenAICompatibleBackend
from cox22.config import Settings, get_settings
from cox22.schemas import ChatCompletionRequest


def build_backend(settings: Settings) -> InferenceBackend:
    if settings.backend == "mock":
        return MockBackend(model_id=settings.mock_model_id)
    if settings.backend == "openai-compatible":
        return OpenAICompatibleBackend(
            base_url=settings.upstream_base_url,
            api_key=settings.upstream_api_key,
            timeout_seconds=settings.request_timeout_seconds,
        )
    raise ValueError(f"Unsupported backend mode: {settings.backend}")


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings or get_settings()
    backend = build_backend(config)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        yield
        await backend.close()

    app = FastAPI(
        title=config.app_name,
        version=__version__,
        description="Model-independent inference gateway and orchestration foundation.",
        lifespan=lifespan,
    )
    app.state.backend = backend
    app.state.settings = config

    @app.get("/healthz", tags=["operations"])
    async def health() -> dict[str, str]:
        return {
            "status": "ok",
            "service": config.app_name,
            "version": __version__,
            "backend": config.backend,
        }

    @app.get("/v1/models", tags=["inference"])
    async def list_models(request: Request) -> JSONResponse:
        try:
            result = await request.app.state.backend.list_models()
            return JSONResponse(content=result)
        except BackendError as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc

    @app.post("/v1/chat/completions", tags=["inference"])
    async def chat_completions(
        body: ChatCompletionRequest,
        request: Request,
    ) -> JSONResponse:
        if body.stream:
            raise HTTPException(
                status_code=501,
                detail="Streaming is not implemented in COX22 Core 0.1.0.",
            )
        payload: dict[str, Any] = body.model_dump(exclude_none=True)
        try:
            result = await request.app.state.backend.chat_completions(payload)
            return JSONResponse(content=result)
        except BackendError as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc

    return app


app = create_app()
