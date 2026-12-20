# Fog Mode – Smart Train Connection Risk Monitoring System

### Know whether you'll make your next train, even when updates are delayed.

Fog Mode is a smart train connection monitoring system designed to help passengers understand whether they can catch their connecting train when their first train gets delayed.

## Problem Statement

Passengers travelling through multiple trains often face uncertainty when their first train gets delayed.

Most railway applications show train delays, but passengers still need to figure out whether they will make their next connection.

This creates confusion, stress, and difficulty in making timely travel decisions.

## Our Solution

Fog Mode analyzes connecting train journeys and estimates the risk of missing the next train.

Users enter their first train, second train, interchange station, and available transfer time. The system evaluates the connection and provides a risk level, explanation, and recommendation.

## Key Features

- **Connection Risk Analysis:** Estimates the risk of missing a connecting train.
- **Risk Monitoring:** Periodically checks journeys for changes in risk.
- **Smart Notifications:** Sends email alerts when the risk level changes.
- **Travel Recommendations:** Provides guidance based on the estimated connection risk.
- **Demo Scenarios:** Demonstrates how the system responds to different possible travel situations.

## Technology Stack

| Technology | Purpose |
|---|---|
| React.js | User interface |
| Vite | Frontend development |
| Python | Backend logic |
| FastAPI | Local API |
| AWS Lambda | Serverless backend processing |
| Amazon DynamoDB | Cloud data storage |
| Amazon EventBridge | Scheduled monitoring |
| Amazon SES | Email notifications |
| AWS SAM CLI | Serverless application build and deployment |

## Project Architecture

```text
Passenger
    |
    v
React Application
    |
    v
Backend API
    |
    v
Connection Risk Engine
    |
    +---- Train Data
    |
    +---- Risk Analysis
    |
    +---- Monitoring
    |
    +---- Notifications

AWS Architecture:
AWS Lambda
    |
    +---- Amazon DynamoDB
    |
    +---- Amazon EventBridge
    |
    +---- Amazon SES
```

## Getting Started

### Prerequisites

- Python 3
- Node.js and npm
- Git

### Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Fog-Mode
```

### Run the Backend

Open Terminal 1:

```powershell
cd Backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Run the Frontend

Open Terminal 2 from the project root:

```powershell
cd Frontend
npm install
npm run dev
```

Open the local URL displayed in your terminal.

Backend API documentation:

`http://127.0.0.1:8000/docs`

## Demo Scenarios

Fog Mode includes predefined sample scenarios to demonstrate how the system responds under different travel conditions.

- **Safe:** A connection with sufficient transfer time.
- **At Risk:** A delayed first train with very little transfer time remaining.
- **Likely to Miss:** A situation where the delay makes the connection difficult.
- **Uncertain:** A situation where train information is outdated.

These scenarios use sample data. They are designed to demonstrate system behaviour and do not represent live railway journeys or real-time train information.

## Current Development Status

Fog Mode is an ongoing hackathon project.

- React-based user interface.
- Local Python backend.
- Train connection risk analysis.
- AWS serverless architecture prepared.
- Real-time railway data integration is pending.
- AWS cloud deployment and live notification delivery are not yet fully verified.

## Team Nightcoders

- **Team Leader:** Divyanshu Tewari
- **Team Members:** Mahima Bisht and Anjani Joshi

## Future Scope

- Integration with reliable real-time railway data.
- Improved connection risk prediction.
- Better platform transfer time estimation.
- More advanced monitoring and notifications.
- Scalable cloud deployment.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

**Fog Mode – Don't just track your train. Protect your connection.**