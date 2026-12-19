
from datetime import datetime, timezone

from botocore.exceptions import ClientError
from app.aws.dynamodb import get_all_trips, table


def add_notification(trip_id, message, risk_level, previous_risk):
    timestamp = datetime.now(timezone.utc).isoformat()

    notification = {
        "message": message,
        "risk_level": risk_level,
        "created_at": timestamp
    }

    try:
        table.update_item(
            Key={"trip_id": str(trip_id)},
            UpdateExpression=(
                "SET last_risk = :current, "
                "updated_at = :updated, "
                "notifications = list_append("
                "if_not_exists(notifications, :empty), :new)"
            ),
            ConditionExpression="last_risk = :previous",
            ExpressionAttributeValues={
                ":current": risk_level,
                ":previous": previous_risk,
                ":updated": timestamp,
                ":empty": [],
                ":new": [notification]
            }
        )
        return True

    except ClientError as error:
        if error.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return False
        raise


def get_notifications():
    trips = get_all_trips()
    notifications = []

    for trip in trips:
        for notification in trip.get("notifications", []):
            notifications.append({
                "trip_id": trip.get("trip_id"),
                **notification
            })

    notifications.sort(
        key=lambda item: item.get("created_at", ""),
        reverse=True
    )

    return notifications
