
import json

from app.database import get_trip
from app.train_data import get_train
from app.risk import calculate_connection_risk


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
        trip_id = body.get("trip_id")

        if not trip_id:
            return response(400, {"error": "trip_id is required."})

        trip = get_trip(trip_id)

        if not trip or not trip.get("active", False):
            return response(404, {"error": "Active trip not found."})

        first_train = get_train(trip["first_train"])
        second_train = get_train(trip["second_train"])

        if not first_train or not second_train:
            return response(404, {"error": "Train data not found."})

        result = calculate_connection_risk(
            first_train,
            second_train,
            trip["transfer_minutes"]
        )

        return response(200, {
            "trip_id": trip_id,
            "first_train": first_train["train_name"],
            "second_train": second_train["train_name"],
            "connection_analysis": result
        })

    except (ValueError, TypeError, KeyError) as error:
        return response(400, {"error": str(error)})

    except Exception:
        return response(500, {"error": "Unable to check trip."})
