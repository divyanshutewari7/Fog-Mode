
import os
import logging

from datetime import datetime, timezone, timedelta

from app.aws.dynamodb import (
    get_all_trips,
    get_trip,
    update_analysis,
    table
)
from app.aws.notifications import add_notification
from app.train_data import get_train_data
from app.risk import calculate_risk
from app.aws.sns_notify import send_notification

logger = logging.getLogger()
logger.setLevel(logging.INFO)

STALE_AFTER = max(
    1,
    int(os.getenv("UPDATE_STALE_AFTER_MINUTES", "15"))
)

CHECK_INTERVALS = {
    "LOW": 15,
    "MEDIUM": 5,
    "HIGH": 2
}


def is_check_due(trip):
    next_check = trip.get("next_check_at")

    if not next_check:
        return True

    try:
        scheduled = datetime.fromisoformat(
            next_check.replace("Z", "+00:00")
        )
        return datetime.now(timezone.utc) >= scheduled

    except (ValueError, TypeError):
        return True


def save_next_check(trip_id, risk_level):
    if risk_level == "MISSED":
        table.update_item(
            Key={"trip_id": str(trip_id)},
            UpdateExpression="SET active = :inactive",
            ExpressionAttributeValues={
                ":inactive": False
            }
        )
        return

    interval = CHECK_INTERVALS.get(risk_level, 5)

    next_check = (
        datetime.now(timezone.utc)
        + timedelta(minutes=interval)
    ).isoformat()

    table.update_item(
        Key={"trip_id": str(trip_id)},
        UpdateExpression="SET next_check_at = :next",
        ExpressionAttributeValues={
            ":next": next_check
        }
    )


def monitor_trip(trip):
    trip_id = trip["trip_id"]

    if not trip.get("active", False):
        return "SKIPPED"

    if not is_check_due(trip):
        return "NOT_DUE"

    first_train = get_train_data(trip["first_train"])
    second_train = get_train_data(trip["second_train"])

    analysis = calculate_risk(
        first_train=first_train,
        second_train=second_train,
        transfer_minutes=int(trip["transfer_minutes"]),
        stale_after_minutes=STALE_AFTER
    )

    previous_risk = trip.get("last_risk", "NOT_CHECKED")
    current_risk = analysis["risk_level"]

    update_analysis(trip_id, analysis)

    if previous_risk != current_risk:
        recorded = add_notification(
            trip_id=trip_id,
            message=(
                f"Risk changed from {previous_risk} "
                f"to {current_risk}. "
                f"{analysis.get('message', '')}"
            ),
            risk_level=current_risk,
            previous_risk=previous_risk
        )

        if recorded and trip.get("email"):
            message = (
                f"Fog Mode Connection Alert\n\n"
                f"Trip ID: {trip_id}\n"
                f"First Train: {trip['first_train']}\n"
                f"Second Train: {trip['second_train']}\n"
                f"Risk Level: {current_risk}\n"
                f"Details: {analysis['message']}\n"
                f"Recommendation: {analysis['recommendation']}"
            )

            try:
                send_notification(
                    email=trip["email"],
                    subject=f"Fog Mode Alert: {current_risk}",
                    message=message
                )
            except Exception:
                logger.exception(
                    "Email delivery failed for trip %s",
                    trip_id
                )

    save_next_check(trip_id, current_risk)

    return current_risk


def lambda_handler(event, context):
    checked = 0
    skipped = 0
    failed = 0

    trip_id = event.get("trip_id")

    if trip_id:
        trips = [get_trip(trip_id)]
        if not trips[0]:
            return {
                "statusCode": 404,
                "message": "Trip not found."
            }
    else:
        trips = get_all_trips()

    for trip in trips:
        if not trip.get("active", False):
            continue

        try:
            result = monitor_trip(trip)

            if result == "NOT_DUE":
                skipped += 1
            else:
                checked += 1

        except Exception:
            failed += 1
            logger.exception(
                "Monitoring failed for trip %s",
                trip.get("trip_id", "UNKNOWN")
            )

    return {
        "statusCode": 200,
        "checked": checked,
        "skipped": skipped,
        "failed": failed,
        "message": "Adaptive monitoring cycle completed."
    }
