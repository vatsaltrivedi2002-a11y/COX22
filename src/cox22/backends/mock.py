"""Deterministic mock backend for local development and tests."""

from __future__ import annotations

import time
import uuid
from typing import Any


class MockBackend:
    def __init__(self, model_id: str = "cox22-mock") -> None:
        self.model_id = model_id

    async def list_models(self) -> dict[str, Any]:
        return {
            "object": "list",
            "data": [{"id": self.model_id, "object": "model", "owned_by": "cox22"}],
        }

    async def chat_completions(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": f"chatcmpl-{uuid.uuid4().hex[:16]}",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": payload.get("model", self.model_id),
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": (
                            "COX22 mock backend is active. This is a development response, "
                            "not output from a language model. Configure an OpenAI-compatible "
                            "vLLM or SGLang endpoint to run real inference."
                        ),
                    },
                    "finish_reason": "stop",
                }
            ],
        }

    async def close(self) -> None:
        return None
