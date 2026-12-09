from fastapi.testclient import TestClient

from cox22.app import create_app
from cox22.config import Settings


def make_client() -> TestClient:
    settings = Settings(backend="mock", environment="test", mock_model_id="test-model")
    return TestClient(create_app(settings))


def test_health_endpoint_reports_mock_backend() -> None:
    with make_client() as client:
        response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["backend"] == "mock"


def test_model_list_returns_configured_mock_model() -> None:
    with make_client() as client:
        response = client.get("/v1/models")

    assert response.status_code == 200
    assert response.json()["data"][0]["id"] == "test-model"


def test_chat_completion_returns_explicit_mock_response() -> None:
    with make_client() as client:
        response = client.post(
            "/v1/chat/completions",
            json={
                "model": "test-model",
                "messages": [{"role": "user", "content": "Hello COX22"}],
            },
        )

    assert response.status_code == 200
    body = response.json()
    assert body["object"] == "chat.completion"
    assert "mock backend is active" in body["choices"][0]["message"]["content"]


def test_streaming_is_not_silently_claimed_as_supported() -> None:
    with make_client() as client:
        response = client.post(
            "/v1/chat/completions",
            json={
                "model": "test-model",
                "messages": [{"role": "user", "content": "Hello"}],
                "stream": True,
            },
        )

    assert response.status_code == 501


def test_openai_compatible_backend_keeps_v1_base_path() -> None:
    from cox22.backends.openai_compatible import OpenAICompatibleBackend

    backend = OpenAICompatibleBackend("http://localhost:8001/v1")
    request = backend._client.build_request("GET", "models")

    assert str(request.url) == "http://localhost:8001/v1/models"

    import asyncio

    asyncio.run(backend.close())
