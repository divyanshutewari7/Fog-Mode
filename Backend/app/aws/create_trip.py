
import json
import uuid
import logging

from datetime import datetime, timezone

from app.aws.dynamodb import save_trip
from app.train_data import validate_connection, get_train_data
from app.risk import calculate_risk

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body, default=str)
    }


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")

        if not isinstance(body, dict):
            return response(400, {
                "error": "Request body must be a JSON object."
            })

        first_train = str(body.get("first_train", "")).strip()
        second_train = str(body.get("second_train", "")).strip()
        station = str(body.get("interchange_station", "")).strip()
        email = str(body.get("email", "")).strip()

        raw_transfer = body.get("transfer_minutes", 0)

        if (
            isinstance(raw_transfer, bool)
            or not isinstance(raw_transfer, (int, str))
            or not str(raw_transfer).strip().isdigit()
        ):
            return response(400, {
                "error": "Transfer time must be a whole number."
            })

        transfer = int(raw_transfer)

        if not first_train or not second_train or not station:
            return response(400, {
                "error": "Both train numbers and interchange station are required."
            })

        if first_train == second_train:
            return response(400, {
                "error": "Select two different trains."
            })

        if transfer < 0 or transfer > 240:
            return response(400, {
                "error": "Transfer time must be between 0 and 240 minutes."
            })

        if email and (
            "@" not in email
            or "." not in email.split("@")[-1]
            or " " in email
        ):
            return response(400, {
                "error": "Invalid email address."
            })

        validation = validate_connection(
            first_train,
            second_train,
            station
        )

        if not validation["valid"]:
            return response(400, {
                "error": validation["message"]
            })

        first_data = get_train_data(first_train)
        second_data = get_train_data(second_train)

        analysis = calculate_risk(
            first_train=first_data,
            second_train=second_data,
            transfer_minutes=transfer
        )

        now = datetime.now(timezone.utc).isoformat()

        trip = {
            "trip_id": str(uuid.uuid4()),
            "first_train": first_train,
            "second_train": second_train,
            "interchange_station": station,
            "transfer_minutes": transfer,
            "email": email,
            "created_at": now,
            "updated_at": now,
            "active": True,
            "last_risk": analysis["risk_level"],
            "latest_analysis": analysis
        }

        save_trip(trip)

        return response(201, {
            "message": "Trip created successfully.",
            "trip": trip,
            "connection_analysis": analysis,
            "data_source": "DEMO"
        })

    except (ValueError, TypeError, json.JSONDecodeError) as error:
        return response(400, {
            "error": str(error)
        })

    except Exception:
        logger.exception("Create trip failed")
        return response(500, {
            "error": "Unable to create trip."
        })
