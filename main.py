import json

# from agents.web_search_agent import web_search_agent
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse
from langchain_core.messages import AIMessage, AIMessageChunk, HumanMessage


import os

# from orchestration.supervisor import supervisor_agent
# from orchestration.router import router

load_dotenv()

app = FastAPI(title="ASSIST Workshop API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    chat_id: str


# ── Endpoints ─────────────────────────────────────────────────────────────────


@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """Stream agent tokens back to the client via Server-Sent Events."""

    async def generate():
        print(request.message)
        # try:
        #     async for data in web_search_agent.astream(
        #         {"messages": [HumanMessage(content=request.message)]},
        #         stream_mode="messages",
        #         config={"configurable": {"thread_id": request.chat_id}},
        #     ):
        #         message_chunk, metadata = data

        #         if (
        #             getattr(message_chunk, "additional_kwargs", {}).get("lc_source")
        #             == "summarization"
        #         ):
        #             continue
        #         if (
        #             isinstance(metadata, dict)
        #             and metadata.get("lc_source") == "summarization"
        #         ):
        #             continue

        #         if (
        #             isinstance(metadata, dict)
        #             and metadata.get("langgraph_node") == "classify"
        #         ):
        #             continue

        #         if isinstance(message_chunk, (AIMessageChunk, AIMessage)):
        #             content = message_chunk.content
        #             if content:
        #                 yield {
        #                     "data": json.dumps({"type": "token", "content": content})
        #                 }
        #     yield {"data": json.dumps({"type": "done"})}
        # except Exception as exc:
        #     yield {"data": json.dumps({"type": "error", "content": str(exc)})}

    return EventSourceResponse(generate())


@app.get("/health")
async def health():
    return {"status": "ok"}


# ── Run ───────────────────────────────────────────────────────────────────────
# Start with:  uvicorn main:app --reload
