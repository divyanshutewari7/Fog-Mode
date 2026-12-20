
import asyncio
import os

from app.database import (
    get_all_trips,
    get_trip,
    update_analysis
)

from app.train_data import (
    get_train_data,
    find_alternative_trains
)

from app.risk import calculate_risk
from app.notify import create_notification


MONITOR_INTERVAL = max(
    5,
    int(os.getenv("MONITOR_INTERVAL_SECONDS", "60"))
)

STALE_AFTER = max(
    1,
    int(os.getenv("UPDATE_STALE_AFTER_MINUTES", "15"))
)


def check_trip(trip_id):
    trip = get_trip(trip_id)

    if not trip or trip["status"] != "ACTIVE":
        return None

    first_train = get_train_data(trip["first_train"])
    second_train = get_train_data(trip["second_train"])

    analysis = calculate_risk(
        first_train=first_train,
        second_train=second_train,
        transfer_minutes=trip["transfer_minutes"],
        stale_after_minutes=STALE_AFTER
    )

    level = analysis["risk_level"]

    alternatives = []

    if level in ("MEDIUM", "HIGH", "MISSED"):
        alternatives = find_alternative_trains(
            interchange_station=trip["interchange_station"],
            destination=second_train.get("destination"),
            exclude_train_numbers=[
                trip["first_train"],
                trip["second_train"]
            ]
        )

    analysis["alternative_trains"] = alternatives

    previous = trip.get("latest_analysis") or {}
    previous_risk = previous.get("risk_level")

    update_analysis(trip_id, analysis)

    if previous_risk != level:
        create_notification(trip_id, analysis)

    return {
        "trip_id": trip_id,
        "first_train": first_train,
        "second_train": second_train,
        "connection_analysis": analysis,
        "alternative_trains": alternatives
    }


async def monitoring_loop():
    while True:
        try:
            trips = get_all_trips()

            for trip in trips:
                if trip["status"] != "ACTIVE":
                    continue

                try:
                    check_trip(trip["id"])

                except Exception as error:
                    print(
                        f"Error monitoring trip "
                        f"{trip['id']}: {error}"
                    )

        except Exception as error:
            print(f"Monitoring cycle error: {error}")

        await asyncio.sleep(MONITOR_INTERVAL)
