# ChatGPT Clone

A full-stack ChatGPT-style chat application with a React frontend and FastAPI backend.

## Project structure

```
chat_gpt_clone/
├── docs/           # Documentation
├── frontend/       # React + Vite UI
├── backend/        # FastAPI server & API routes
├── prompts/        # System prompts & templates
├── storage/        # Chat history & uploads (gitignored at runtime)
├── tests/          # Integration & unit tests
├── scripts/        # Dev & deployment scripts
├── .gitignore
├── README.md
└── .env.example
```

## Quick start

### 1. Configure environment

```bash
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
```

### 2. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173).

## Scripts

| Script | Description |
|--------|-------------|
| `scripts/dev.ps1` | Start backend + frontend (Windows) |
| `scripts/dev.sh` | Start backend + frontend (Unix) |

## License

MIT
