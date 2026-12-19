
import json
from app.train_data import get_train, get_all_trains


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
        params = event.get("queryStringParameters") or {}
        train_number = params.get("train_number")

        if train_number:
            train = get_train(train_number)

            if not train:
                return response(404, {"error": "Train not found."})

            return response(200, {"train": train})

        return response(200, {
            "trains": get_all_trains(),
            "data_source": "DEMO"
        })

    except Exception:
        return response(500, {"error": "Unable to retrieve train status."})
