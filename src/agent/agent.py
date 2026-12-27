import os

from dotenv import load_dotenv
from pydantic_ai import Agent

from src.agent.deps import AgentDeps
from src.agent.prompts import SYSTEM_PROMPT
from src.agent.tools import (
    ai_add_item,
    ai_delete_item,
    ai_get_by_name,
    ai_show_items,
    ai_update_item,
)

DEFAULT_LLM_MODEL = "google:gemini-3.1-flash-lite"


def get_llm_model() -> str:
    load_dotenv()
    configured_model = os.getenv("LLM_MODEL", "").strip()
    if configured_model:
        return configured_model
    return DEFAULT_LLM_MODEL


def create_procurement_agent() -> Agent[AgentDeps, str]:
    return Agent(
        model=get_llm_model(),
        deps_type=AgentDeps,
        system_prompt=SYSTEM_PROMPT,
        defer_model_check=True,
        tools=[
            ai_get_by_name,
            ai_show_items,
            ai_add_item,
            ai_update_item,
            ai_delete_item,
        ],
    )


product_agent = create_procurement_agent()
