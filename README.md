# Fog-Mode
Smart Train Connection Risk Monitoring System
#  Fog Mode
### Smart Train Connection Risk Monitoring System

**Know whether you'll make your next train — even when the updates are outdated.**

Fog Mode is a smart train connection monitoring system designed to help passengers manage connecting train journeys. Instead of simply showing train delays, Fog Mode evaluates whether a passenger is likely to catch their next connecting train.

## Problem Statement

Passengers travelling through multiple trains often face uncertainty when their first train gets delayed.

Existing railway tracking applications primarily focus on displaying train status and delays. They don't necessarily answer the most important question:

**"Will I make my connecting train?"**

This becomes even more challenging when train updates are delayed or outdated.

## Our Solution

Fog Mode analyses connecting train journeys and estimates the risk of missing the next train by considering:

- First train's arrival delay.
- Second train's scheduled departure.
- Available platform transfer time.
- Time remaining between connections.
- Freshness of the latest train updates.

The system aims to notify passengers when their connection becomes risky and help them explore alternative travel options.

##  Key Features

- **Connection Risk Analysis:** Estimates the likelihood of missing a connecting train.
- **Delay Monitoring:** Tracks delays affecting the first train.
- **Update Freshness:** Considers how recent the available train information is.
- **Transfer Time Analysis:** Accounts for the time required to change platforms.
- **Alternative Train Suggestions:** Helps users explore other possible connections.
- **Smart Notifications:** Planned alerts when connection risk increases.

## Technology Stack

| Technology | Purpose |
|---|---|
| React.js | User interface |
| Vite | Frontend development |
| Python | Backend logic |
| AWS Lambda | Serverless processing |
| Amazon API Gateway | API management |
| Amazon DynamoDB | Data storage |
| Amazon EventBridge Scheduler | Scheduled monitoring |
| Amazon SNS | Notifications |
| AWS Amplify | Frontend hosting |
| AWS CloudWatch | Monitoring and logs |

*The AWS components represent the planned architecture; integration status will be updated as development progresses.*

##  Project Architecture

```text
User
  |
  v
React Application
  |
  v
Amazon API Gateway
  |
  v
AWS Lambda (Python)
  |
  +---- Train Data
  |
  +---- Connection Risk Engine
  |
  +---- Amazon DynamoDB
  |
  +---- EventBridge Scheduler
  |
  +---- Amazon SNS Notifications
```

##  Getting Started

### Prerequisites

- Node.js and npm
- Python 3
- Git

### Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Fog-Mode
```

### Run the Frontend

```bash
cd Frontend
npm install
npm run dev
```

Open the local URL displayed in your terminal.

## Project Structure

```text
Fog-Mode/
│
├── Frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── Services/
│   │   ├── data/
│   │   └── styles/
│   ├── index.html
│   └── package.json
│
├── Backend/
├── AWS/
├── docs/
├── .gitignore
└── README.md
```

*The structure will evolve as the team integrates the backend and AWS services.*

##  Current Development Status

Fog Mode is currently under active development as a hackathon project.

- Frontend prototype: In development.
- Train information: Demo data currently used.
- Connection risk engine: Under development.
- Real-time railway data integration: Pending.
- AWS integration: Planned.
- Notification system: Planned.

**Note:** Demo train information and risk estimates should not be treated as actual railway schedules or guaranteed travel advice.

##  Team Night Coders

Built by **Team Night Coders** for Hack Winters.

## Future Scope

- Integration with reliable real-time railway data sources.
- More accurate platform transfer time estimation.
- Improved risk prediction using historical delay patterns.
- Automated connection monitoring.
- Email and mobile notifications.
- Scalable AWS-based deployment.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

**Fog Mode — Don't just track your train. Protect your connection.**
