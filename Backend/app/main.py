
import asyncio
import uuid

from contextlib import asynccontextmanager
from datetime import datetime, timezone

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import TripCreate

from app.database import (
    initialize_database,
    save_trip,
    get_trip,
    get_all_trips,
    get_notifications,
    delete_trip,
    update_analysis
)

from app.train_data import (
    get_train_data,
    validate_connection,
    find_alternative_trains
)

from app.risk import calculate_risk
from app.monitor import check_trip, monitoring_loop
from app.notify import create_notification


monitor_task = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global monitor_task

    initialize_database()

    monitor_task = asyncio.create_task(
        monitoring_loop(),
        name="fog-mode-monitor"
    )

    app.state.monitor_task = monitor_task

    try:
        yield

    finally:
        if monitor_task and not monitor_task.done():
            monitor_task.cancel()

            try:
                await monitor_task
            except asyncio.CancelledError:
                pass
            except Exception as error:
                print(f"Monitoring shutdown error: {error}")

        monitor_task = None
        app.state.monitor_task = None


app = FastAPI(
    title="Fog Mode API",
    description="Smart Train Connection Assistant",
    version="2.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "application": "Fog Mode",
        "status": "running",
        "version": "2.0.0"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "database": "configured",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/health/database")
def database_health():
    try:
        initialize_database()

        return {
            "status": "connected",
            "database": "SQLite"
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )


@app.post("/api/trips")
@app.post("/api/trips/create")
def create_trip(payload: TripCreate):

    connection = validate_connection(
        payload.first_train,
        payload.second_train,
        payload.interchange_station
    )

    if not connection["valid"]:
        raise HTTPException(
            status_code=400,
            detail=connection["message"]
        )

    trip_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()

    trip = {
        "id": trip_id,
        "first_train": payload.first_train,
        "second_train": payload.second_train,
        "interchange_station": payload.interchange_station,
        "transfer_minutes": payload.transfer_minutes,
        "email": payload.email,
        "created_at": now
    }

    save_trip(trip)

    first_train = get_train_data(payload.first_train)
    second_train = get_train_data(payload.second_train)

    analysis = calculate_risk(
        first_train=first_train,
        second_train=second_train,
        transfer_minutes=payload.transfer_minutes
    )

    alternatives = []

    if analysis["risk_level"] in ("MEDIUM", "HIGH", "MISSED"):
        alternatives = find_alternative_trains(
            interchange_station=payload.interchange_station,
            destination=second_train.get("destination"),
            exclude_train_numbers=[
                payload.first_train,
                payload.second_train
            ]
        )

    analysis["alternative_trains"] = alternatives

    update_analysis(trip_id, analysis)
    create_notification(trip_id, analysis)

    return {
        "message": "Trip created successfully",
        "trip": {
            **trip,
            "status": "ACTIVE"
        },
        "first_train": first_train,
        "second_train": second_train,
        "connection_analysis": analysis,
        "alternative_trains": alternatives
    }


@app.get("/api/trips")
def list_trips():
    return {
        "trips": get_all_trips()
    }


@app.get("/api/trips/{trip_id}")
def trip_details(trip_id: str):
    trip = get_trip(trip_id)

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    return {
        "trip": trip
    }


@app.post("/api/trips/{trip_id}/check")
def manually_check_trip(trip_id: str):
    result = check_trip(trip_id)

    if not result:
        trip = get_trip(trip_id)

        if not trip:
            raise HTTPException(
                status_code=404,
                detail="Trip not found"
            )

        raise HTTPException(
            status_code=400,
            detail="Trip is not active"
        )

    return result


@app.get("/api/trips/{trip_id}/status")
def get_trip_status(trip_id: str):
    trip = get_trip(trip_id)

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    analysis = trip["latest_analysis"] or {}

    return {
        "trip_id": trip_id,
        "status": trip["status"],
        "analysis": analysis,
        "alternative_trains": analysis.get("alternative_trains", [])
    }


@app.get("/api/notifications")
def list_notifications():
    return {
        "notifications": get_notifications()
    }


@app.delete("/api/trips/{trip_id}")
def remove_trip(trip_id: str):
    deleted = delete_trip(trip_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    return {
        "message": "Trip deleted successfully",
        "trip_id": trip_id
    }
