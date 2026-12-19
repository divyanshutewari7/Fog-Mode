
import json
import logging

from app.aws.dynamodb import get_trip
from app.train_data import get_train_data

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
        params = event.get("queryStringParameters") or {}
        trip_id = params.get("trip_id")

        if not trip_id:
            return response(400, {
                "error": "trip_id query parameter is required."
            })

        trip = get_trip(trip_id)

        if not trip:
            return response(404, {
                "error": "Trip not found."
            })

        first_train = get_train_data(trip["first_train"])
        second_train = get_train_data(trip["second_train"])

        return response(200, {
            "trip": trip,
            "first_train": first_train,
            "second_train": second_train,
            "connection_analysis": trip.get("latest_analysis"),
            "data_source": "DEMO"
        })

    except Exception:
        logger.exception("Get status failed")
        return response(500, {
            "error": "Unable to retrieve trip status."
        })
