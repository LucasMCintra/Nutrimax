import json

import httpx
import pytest
from prometheus_client import CONTENT_TYPE_LATEST
from app.ai_provider import AnalysisProviderError, GoogleAIStudioProvider, MealImage


def test_google_provider_sends_image_and_parses_structured_response() -> None:
    requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(
            200,
            json={
                "candidates": [
                    {
                        "content": {
                            "parts": [
                                {
                                    "text": json.dumps(
                                        {
                                            "items": [
                                                {
                                                    "food_name": "Banana",
                                                    "quantity": 1,
                                                    "unit": "unidade",
                                                    "calories": 90,
                                                    "protein": 1,
                                                    "carbohydrates": 23,
                                                    "fat": 0,
                                                    "confidence": 0.91,
                                                }
                                            ]
                                        }
                                    )
                                }
                            ]
                        }
                    }
                ]
            },
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    provider = GoogleAIStudioProvider(
        api_key="test-key",
        model="gemini-test",
        api_url="https://example.test/v1beta/models",
        client=client,
    )
    items = provider.analyze_meal(MealImage(data=b"image", mime_type="image/jpeg"))

    assert items[0].food_name == "Banana"
    request = requests[0]
    assert request.headers["x-goog-api-key"] == "test-key"
    body = json.loads(request.content)
    assert body["generationConfig"]["responseMimeType"] == "application/json"
    assert body["contents"][0]["parts"][0]["inline_data"]["mime_type"] == "image/jpeg"


def test_google_provider_rejects_missing_key() -> None:
    provider = GoogleAIStudioProvider(
        api_key="", model="gemini-test", client=httpx.Client()
    )
    with pytest.raises(AnalysisProviderError, match="not configured") as error:
        provider.analyze_meal(MealImage(data=b"image", mime_type="image/jpeg"))
    assert error.value.code == "provider_not_configured"


def test_google_provider_retries_temporary_failures() -> None:
    attempts = []

    def handler(request: httpx.Request) -> httpx.Response:
        attempts.append(request)
        if len(attempts) < 3:
            return httpx.Response(503, json={"error": {"status": "UNAVAILABLE"}})
        return httpx.Response(
            200,
            json={
                "candidates": [
                    {"content": {"parts": [{"text": json.dumps({"items": []})}]}}
                ]
            },
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    provider = GoogleAIStudioProvider(
        api_key="test-key", client=client, max_retries=2, retry_backoff_seconds=0
    )
    assert provider.analyze_meal(MealImage(data=b"image", mime_type="image/jpeg")) == []
    assert len(attempts) == 3


def test_google_provider_rejects_invalid_response() -> None:
    client = httpx.Client(
        transport=httpx.MockTransport(
            lambda request: httpx.Response(
                200,
                json={"candidates": [{"content": {"parts": [{"text": "not-json"}]}}]},
            )
        )
    )
    provider = GoogleAIStudioProvider(api_key="test-key", client=client)
    with pytest.raises(AnalysisProviderError, match="invalid analysis") as error:
        provider.analyze_meal(MealImage(data=b"image", mime_type="image/jpeg"))
    assert error.value.code == "provider_invalid_response"


def test_metrics_endpoint():
    from fastapi.testclient import TestClient
    from app.main import app

    client = TestClient(app)
    response = client.get("/api/v1/metrics")
    assert response.status_code == 200
    assert CONTENT_TYPE_LATEST in response.headers["content-type"]
    # Check that metrics exist
    assert b"ai_analysis_latency_seconds" in response.content
    assert b"ai_analysis_retries_total" in response.content
    assert b"ai_analysis_http_status_total" in response.content
    assert b"ai_analysis_image_size_bytes" in response.content
    assert b"ai_analysis_model_used" in response.content
    assert b"process_uptime_seconds" in response.content
