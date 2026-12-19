
import json
import os
import hmac
import re

from app.aws import create_trip, check_trip, get_status
from app.aws.dynamodb import get_all_trips
from app.aws.notifications import get_notifications

API_KEY = os.getenv("FOG_MODE_API_KEY", "")


def response(status_code, data):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(data, default=str)
    }


def lambda_handler(event, context):
    headers = event.get("headers") or {}
    supplied_key = (
        headers.get("x-api-key")
        or headers.get("X-Api-Key")
        or ""
    )

    if not API_KEY or not hmac.compare_digest(
        str(supplied_key), API_KEY
    ):
        return response(401, {"error": "Unauthorized"})

    method = event.get("requestContext", {}).get("http", {}).get("method", "")
    path = event.get("rawPath", "/")

    if method == "GET" and path == "/api/health":
        return response(200, {
            "status": "healthy",
            "service": "Fog Mode AWS"
        })

    if method == "POST" and path == "/api/trips":
        return create_trip.lambda_handler(event, context)

    match = re.fullmatch(r"/api/trips/([^/]+)/check", path)
    if method == "POST" and match:
        try:
            body = event.get("body") or "{}"
            body_data = json.loads(body) if isinstance(body, str) else body

            if not isinstance(body_data, dict):
                return response(400, {"error": "JSON body must be an object"})

            body_data["trip_id"] = match.group(1)
            event["body"] = json.dumps(body_data)
        except (json.JSONDecodeError, TypeError):
            return response(400, {"error": "Invalid JSON body"})

        return check_trip.lambda_handler(event, context)

    match = re.fullmatch(r"/api/trips/([^/]+)/status", path)
    if method == "GET" and match:
        event["queryStringParameters"] = {
            "trip_id": match.group(1)
        }
        return get_status.lambda_handler(event, context)

    if method == "GET" and path == "/api/trips":
        return response(200, {"trips": get_all_trips()})

    if method == "GET" and path == "/api/notifications":
        return response(200, {
            "notifications": get_notifications()
        })

    return response(404, {
        "error": "Route not found",
        "path": path,
        "method": method
    })
