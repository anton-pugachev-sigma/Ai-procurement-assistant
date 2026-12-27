from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic_ai.ui.ag_ui import AGUIAdapter

from src.agent.agent import product_agent
from src.agent.deps import AgentDeps

app = FastAPI(title="AI Procurement Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

sessions_by_thread: dict[str, AgentDeps] = {}


def get_session_deps(thread_id: str) -> AgentDeps:
    if thread_id not in sessions_by_thread:
        sessions_by_thread[thread_id] = AgentDeps()
    return sessions_by_thread[thread_id]


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/")
async def run_procurement_agent(request: Request) -> Response:
    request_payload = await request.json()
    thread_id = str(request_payload.get("threadId", "default"))
    session_deps = get_session_deps(thread_id)

    return await AGUIAdapter.dispatch_request(
        request,
        agent=product_agent,
        deps=session_deps,
    )
