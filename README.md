

## Run the connected local demo

Open two terminals from the project root.

**Terminal 1 — Python API gateway**
```powershell
cd Backend
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2 — React frontend**
```powershell
cd Frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The frontend calls the backend at `http://127.0.0.1:8000`.
API documentation is available at `http://127.0.0.1:8000/docs`.

### Demo risk scenarios
- **Safe:** 20-minute delay with a 35-minute connection buffer.
- **At risk:** 45-minute delay with only 5 minutes spare.
- **Likely to miss:** 70-minute delay and a suggested alternative train.
- **Not sure:** train update is 95 minutes old, so the result is marked uncertain.

Select an automatic check interval (1–60 minutes) in the journey form. The backend scheduler performs checks at that interval; the dashboard refreshes its displayed result on the same interval. The **Check now** control runs an immediate manual check.

The local backend uses synthetic demo train information and in-memory trip storage. It is intended for local development and demonstrations, not actual railway travel decisions. Restarting the backend clears saved trips. The AWS SAM template remains a separate deployment path; production deployment requires configuring the AWS resources and per-trip scheduling/notification delivery.
