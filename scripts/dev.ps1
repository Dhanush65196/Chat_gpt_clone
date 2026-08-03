$Root = Split-Path -Parent $PSScriptRoot

Start-Process powershell -ArgumentList @(
  "-NoExit",
  "-Command",
  "cd '$Root\backend'; python -m venv venv; .\venv\Scripts\Activate.ps1; pip install -r requirements.txt; uvicorn app.main:app --reload --port 8000"
)

Start-Process powershell -ArgumentList @(
  "-NoExit",
  "-Command",
  "cd '$Root\frontend'; npm install; npm run dev"
)

Write-Host "Started backend (port 8000) and frontend (port 5173) in separate windows."
