from decimal import Decimal

from pydantic_ai import ModelMessage, ModelResponse, TextPart, ToolCallPart, models
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.models.test import TestModel

from src.agent.agent import product_agent
from src.agent.deps import AgentDeps

models.ALLOW_MODEL_REQUESTS = False


def test_ai_starts_success() -> None:
    deps = AgentDeps()
    with product_agent.override(model=TestModel(call_tools=[])):
        result = product_agent.run_sync("Hi", deps=deps)
    assert isinstance(result.output, str)


def test_ai_add_item_via_agent_success() -> None:
    def fake_model_step(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        if len(messages) == 1:
            return ModelResponse(
                parts=[
                    ToolCallPart(
                        tool_name="ai_add_item",
                        args={
                            "name": "Картофель",
                            "quantity": "5",
                            "unit": "кг",
                        },
                    )
                ]
            )
        return ModelResponse(parts=[TextPart("Картофель добавлен")])

    deps = AgentDeps()
    with product_agent.override(model=FunctionModel(fake_model_step)):
        result = product_agent.run_sync("Добавь 5 кг картофеля", deps=deps)

    cart = deps.purchase.show_items()
    assert result.output == "Картофель добавлен"
    assert len(cart["items"]) == 1
    assert cart["total"] == Decimal("350")


def test_two_sessions_do_not_share_cart() -> None:
    def fake_model_step(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        if len(messages) == 1:
            return ModelResponse(
                parts=[
                    ToolCallPart(
                        tool_name="ai_add_item",
                        args={
                            "name": "Картофель",
                            "quantity": "5",
                            "unit": "кг",
                        },
                    )
                ]
            )
        return ModelResponse(parts=[TextPart("Картофель добавлен")])

    first_session_deps = AgentDeps()
    second_session_deps = AgentDeps()

    with product_agent.override(model=FunctionModel(fake_model_step)):
        product_agent.run_sync("Добавь 5 кг картофеля", deps=first_session_deps)

    assert len(first_session_deps.purchase.show_items()["items"]) == 1
    assert second_session_deps.purchase.show_items()["items"] == []
