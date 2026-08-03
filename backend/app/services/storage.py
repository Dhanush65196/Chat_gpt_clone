import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.config import settings


def _ensure_chats_dir() -> Path:
    settings.chats_dir.mkdir(parents=True, exist_ok=True)
    return settings.chats_dir


def _conversation_path(conversation_id: str) -> Path:
    return _ensure_chats_dir() / f"{conversation_id}.json"


def save_conversation(conversation_id: str, messages: list[dict[str, str]]) -> None:
    first_user = next((m["content"] for m in messages if m["role"] == "user"), "New chat")
    title = first_user[:60] + ("…" if len(first_user) > 60 else "")
    payload = {
        "id": conversation_id,
        "title": title,
        "messages": messages,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    _conversation_path(conversation_id).write_text(
        json.dumps(payload, indent=2),
        encoding="utf-8",
    )


def load_conversation(conversation_id: str) -> dict | None:
    path = _conversation_path(conversation_id)
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def list_conversations() -> list[dict[str, str]]:
    chats_dir = _ensure_chats_dir()
    items: list[dict[str, str]] = []
    for path in chats_dir.glob("*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            items.append(
                {
                    "id": data["id"],
                    "title": data.get("title", "Untitled"),
                    "updated_at": data.get("updated_at", ""),
                }
            )
        except (json.JSONDecodeError, KeyError):
            continue
    items.sort(key=lambda x: x["updated_at"], reverse=True)
    return items


def delete_conversation(conversation_id: str) -> bool:
    path = _conversation_path(conversation_id)
    if not path.exists():
        return False
    path.unlink()
    return True


def new_conversation_id() -> str:
    return str(uuid4())
