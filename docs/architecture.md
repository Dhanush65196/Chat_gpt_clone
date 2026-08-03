# Architecture

## Overview

```
Browser (React)  →  FastAPI backend  →  OpenAI-compatible API
                         ↓
                    storage/chats
```

## Components

| Layer | Tech | Role |
|-------|------|------|
| Frontend | React, Vite, TypeScript | Chat UI, streaming display |
| Backend | FastAPI, Python | REST + SSE, prompt loading, persistence |
| Prompts | Markdown files | Versioned system prompts |
| Storage | Local filesystem | Conversation JSON, optional uploads |

## API (planned)

- `POST /api/chat` — Send a message, stream assistant reply (SSE)
- `GET /api/conversations` — List saved chats
- `GET /api/conversations/{id}` — Load a conversation
- `DELETE /api/conversations/{id}` — Delete a conversation
