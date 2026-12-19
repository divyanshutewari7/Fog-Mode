
import json
import uuid
from datetime import datetime, timezone

from app.database import save_trip
from app.train_data import get_train


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")

        first_number = str(body.get("first_train", "")).strip()
        second_number = str(body.get("second_train", "")).strip()
        email = str(body.get("email", "")).strip()
        transfer = int(body.get("transfer_minutes", 15))

        if not first_number or not second_number or not email:
            return response(400, {
                "error": "Both train numbers and email are required."
            })

        if first_number == second_number:
            return response(400, {
                "error": "Please select two different trains."
            })

        if transfer < 0 or transfer > 240:
            return response(400, {
                "error": "Transfer time must be between 0 and 240 minutes."
            })

        if "@" not in email or "." not in email.split("@")[-1]:
            return response(400, {
                "error": "Please provide a valid email address."
            })

        first_train = get_train(first_number)
        second_train = get_train(second_number)

        if not first_train or not second_train:
            return response(404, {
                "error": "One or both trains were not found in demo data."
            })

        trip = {
            "trip_id": str(uuid.uuid4()),
            "first_train": first_number,
            "second_train": second_number,
            "email": email,
            "transfer_minutes": transfer,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "active": True,
            "last_risk": "NOT_CHECKED"
        }

        save_trip(trip)

        return response(201, {
            "message": "Trip created successfully.",
            "trip": trip
        })

    except (ValueError, TypeError, json.JSONDecodeError) as error:
        return response(400, {"error": str(error)})

    except Exception:
        return response(500, {"error": "Unable to create trip."})
