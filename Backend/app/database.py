
import os
import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone
from contextlib import contextmanager


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    str(BASE_DIR / "fog_mode.db")
)


@contextmanager
def get_connection():
    """
    Open a SQLite connection and always close it.
    Automatically commits successful transactions
    and rolls back failed transactions.
    """
    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=30
    )

    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 30000")

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS trips (
                id TEXT PRIMARY KEY,
                first_train TEXT NOT NULL,
                second_train TEXT NOT NULL,
                interchange_station TEXT NOT NULL,
                transfer_minutes INTEGER NOT NULL,
                email TEXT,
                status TEXT DEFAULT 'ACTIVE',
                latest_analysis TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trip_id TEXT NOT NULL,
                message TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (trip_id) REFERENCES trips(id)
                    ON DELETE CASCADE
            )
        """)


def save_trip(trip):
    with get_connection() as connection:

        connection.execute("""
            INSERT INTO trips (
                id, first_train, second_train,
                interchange_station, transfer_minutes,
                email, status, created_at, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            trip["id"],
            trip["first_train"],
            trip["second_train"],
            trip["interchange_station"],
            trip["transfer_minutes"],
            trip.get("email"),
            "ACTIVE",
            trip["created_at"],
            trip["created_at"]
        ))


def get_trip(trip_id):
    with get_connection() as connection:

        row = connection.execute(
            "SELECT * FROM trips WHERE id = ?",
            (trip_id,)
        ).fetchone()

        if not row:
            return None

        trip = dict(row)

        if trip["latest_analysis"]:
            trip["latest_analysis"] = json.loads(
                trip["latest_analysis"]
            )

        return trip


def get_all_trips():
    with get_connection() as connection:

        rows = connection.execute(
            "SELECT * FROM trips ORDER BY created_at DESC"
        ).fetchall()

        result = []

        for row in rows:
            trip = dict(row)

            if trip["latest_analysis"]:
                trip["latest_analysis"] = json.loads(
                    trip["latest_analysis"]
                )

            result.append(trip)

        return result


def update_analysis(trip_id, analysis):
    now = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        connection.execute("""
            UPDATE trips
            SET latest_analysis = ?, updated_at = ?
            WHERE id = ?
        """, (
            json.dumps(analysis),
            now,
            trip_id
        ))


def add_notification(trip_id, message, risk_level):
    now = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO notifications (
                trip_id, message, risk_level, created_at
            )
            VALUES (?, ?, ?, ?)
        """, (
            trip_id,
            message,
            risk_level,
            now
        ))


def get_notifications():
    with get_connection() as connection:

        rows = connection.execute("""
            SELECT * FROM notifications
            ORDER BY created_at DESC
        """).fetchall()

        return [dict(row) for row in rows]


def delete_trip(trip_id):
    with get_connection() as connection:

        cursor = connection.execute(
            "DELETE FROM trips WHERE id = ?",
            (trip_id,)
        )

        return cursor.rowcount > 0
