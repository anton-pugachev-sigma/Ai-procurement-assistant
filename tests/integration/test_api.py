import pytest
from fastapi.testclient import TestClient
from pydantic_ai import models
from pydantic_ai.models.test import TestModel

from src.agent.agent import product_agent
from src.api.main import app

models.ALLOW_MODEL_REQUESTS = False


def test_api_health_and_ag_ui_endpoint() -> None:
    client = TestClient(app)

    health_response = client.get("/health")
    assert health_response.status_code == 200
    assert health_response.json() == {"status": "ok"}

    ag_ui_payload = {
        "threadId": "thread-1",
        "runId": "run-1",
        "state": {},
        "messages": [
            {
                "id": "msg-1",
                "role": "user",
                "content": "Покажи список закупок",
            }
        ],
        "tools": [],
        "context": [],
        "forwardedProps": {},
    }

    with product_agent.override(model=TestModel(call_tools=[])):
        chat_response = client.post("/", json=ag_ui_payload)

    assert chat_response.status_code == 200
