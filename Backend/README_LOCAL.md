# Fog Mode local backend

## Run on Windows PowerShell
```powershell
cd Backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API gateway base URL: `http://127.0.0.1:8000`
Interactive API docs: `http://127.0.0.1:8000/docs`

The local FastAPI gateway exposes `/api/health`, `/api/trains`, `/api/demo-scenarios`,
`POST /api/trips`, `POST /api/trips/{trip_id}/check`, `/api/trips`, and `/api/notifications`.
A background scheduler checks each active trip at the interval selected when it is created.
The React dashboard also refreshes its displayed result at that interval. This local demo
stores trips in memory; restarting the backend clears them.

This local API is separate from the AWS SAM Lambda deployment in `template.yaml`.
The AWS deployment still needs its own scheduler configuration and DynamoDB/SNS setup.
Demo values are synthetic and are not live Indian Railways data.
