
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
    validate_connection
)

from app.risk import calculate_risk
from app.monitor import check_trip, monitoring_loop
from app.notify import create_notification


monitor_task = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global monitor_task

    # Initialize database before starting the application.
    initialize_database()

    # Start background monitoring.
    monitor_task = asyncio.create_task(
        monitoring_loop(),
        name="fog-mode-monitor"
    )

    app.state.monitor_task = monitor_task

    try:
        yield

    finally:
        # Stop background monitoring during shutdown.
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


# CORS configuration for local frontend development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "application": "Fog Mode",
        "status": "running",
        "version": "2.0.0"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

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


# --------------------------------------------------
# CREATE TRIP
# --------------------------------------------------

@app.post("/api/trips")
@app.post("/api/trips/create")
def create_trip(payload: TripCreate):

    # Validate train connection.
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

    # Save trip to SQLite.
    save_trip(trip)

    # Retrieve demo train information.
    first_train = get_train_data(payload.first_train)
    second_train = get_train_data(payload.second_train)

    # Calculate initial connection risk.
    analysis = calculate_risk(
        first_train=first_train,
        second_train=second_train,
        transfer_minutes=payload.transfer_minutes
    )

    # Save initial analysis.
    update_analysis(trip_id, analysis)

    # Create initial notification.
    create_notification(trip_id, analysis)

    return {
        "message": "Trip created successfully",
        "trip": {
            **trip,
            "status": "ACTIVE"
        },
        "first_train": first_train,
        "second_train": second_train,
        "connection_analysis": analysis
    }


# --------------------------------------------------
# GET ALL TRIPS
# --------------------------------------------------

@app.get("/api/trips")
def list_trips():
    return {
        "trips": get_all_trips()
    }


# --------------------------------------------------
# GET SINGLE TRIP
# --------------------------------------------------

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


# --------------------------------------------------
# MANUAL TRIP CHECK
# --------------------------------------------------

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


# --------------------------------------------------
# GET TRIP STATUS
# --------------------------------------------------

@app.get("/api/trips/{trip_id}/status")
def get_trip_status(trip_id: str):

    trip = get_trip(trip_id)

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    return {
        "trip_id": trip_id,
        "status": trip["status"],
        "analysis": trip["latest_analysis"]
    }


# --------------------------------------------------
# GET NOTIFICATIONS
# --------------------------------------------------

@app.get("/api/notifications")
def list_notifications():
    return {
        "notifications": get_notifications()
    }


# --------------------------------------------------
# DELETE TRIP
# --------------------------------------------------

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
