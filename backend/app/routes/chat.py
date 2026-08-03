import json
from typing import AsyncIterator

import httpx
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.config import settings
from app.services.prompts import load_system_prompt
from app.services.storage import save_conversation

router = APIRouter(tags=["chat"])


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    conversation_id: str | None = None


async def stream_openai(messages: list[dict[str, str]]) -> AsyncIterator[str]:
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    payload = {
        "model": settings.openai_model,
        "messages": messages,
        "stream": True,
    }

    async with httpx.AsyncClient(timeout=60.0) as client:
        async with client.stream(
            "POST",
            f"{settings.openai_base_url.rstrip('/')}/chat/completions",
            headers=headers,
            json=payload,
        ) as response:
            if response.status_code >= 400:
                body = await response.aread()
                raise HTTPException(
                    status_code=response.status_code,
                    detail=body.decode("utf-8", errors="replace"),
                )

            async for line in response.aiter_lines():
                if not line.startswith("data: "):
                    continue
                data = line[6:].strip()
                if data == "[DONE]":
                    yield "data: [DONE]\n\n"
                    break
                yield f"data: {data}\n\n"


@router.post("/chat")
async def chat(request: ChatRequest) -> StreamingResponse:
    if not settings.openai_api_key:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not configured")

    system_prompt = load_system_prompt()
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(message.model_dump() for message in request.messages)

    async def event_generator() -> AsyncIterator[str]:
        assistant_chunks: list[str] = []
        async for chunk in stream_openai(messages):
            if chunk.strip() == "data: [DONE]":
                if request.conversation_id and assistant_chunks:
                    full_reply = "".join(assistant_chunks)
                    updated = request.messages + [
                        ChatMessage(role="assistant", content=full_reply)
                    ]
                    save_conversation(
                        request.conversation_id,
                        [m.model_dump() for m in updated],
                    )
                yield chunk
                continue

            payload = chunk.removeprefix("data: ").strip()
            try:
                parsed = json.loads(payload)
                delta = parsed["choices"][0]["delta"].get("content") or ""
                if delta:
                    assistant_chunks.append(delta)
            except (json.JSONDecodeError, KeyError, IndexError):
                pass
            yield chunk

    return StreamingResponse(event_generator(), media_type="text/event-stream")
