"""Backend protocol and normalized error type."""

from typing import Any, Protocol


class BackendError(RuntimeError):
    """Raised when an inference backend cannot complete a request."""


class InferenceBackend(Protocol):
    async def list_models(self) -> dict[str, Any]: ...

    async def chat_completions(self, payload: dict[str, Any]) -> dict[str, Any]: ...

    async def close(self) -> None: ...
