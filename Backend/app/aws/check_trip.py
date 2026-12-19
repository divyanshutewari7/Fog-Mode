
import json
import logging

from app.aws.dynamodb import get_trip, update_analysis
from app.aws.notifications import add_notification
from app.train_data import get_train_data
from app.risk import calculate_risk
from app.aws.sns_notify import send_notification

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

        trip_id = body.get("trip_id")

        if not trip_id:
            return response(400, {
                "error": "trip_id is required."
            })

        trip = get_trip(trip_id)

        if not trip or not trip.get("active", False):
            return response(404, {
                "error": "Active trip not found."
            })

        first_train = get_train_data(trip["first_train"])
        second_train = get_train_data(trip["second_train"])

        analysis = calculate_risk(
            first_train=first_train,
            second_train=second_train,
            transfer_minutes=int(trip["transfer_minutes"])
        )

        previous_risk = trip.get("last_risk", "NOT_CHECKED")
        current_risk = analysis["risk_level"]

        update_analysis(trip_id, analysis)

        notification = None

        if previous_risk != current_risk:
            history_message = (
                f"Risk changed from {previous_risk} to {current_risk}. "
                f"{analysis.get('message', '')}"
            )

            recorded = add_notification(
                trip_id=trip_id,
                message=history_message,
                risk_level=current_risk,
                previous_risk=previous_risk
            )

            if not recorded:
                notification = {
                    "history_saved": False,
                    "message": "Risk was already updated by another process."
                }

            elif trip.get("email"):
                try:
                    notification = send_notification(
                        email=trip["email"],
                        subject=f"Fog Mode Alert: {current_risk}",
                        message=(
                            f"Fog Mode Connection Alert\n\n"
                            f"Risk Level: {current_risk}\n"
                            f"Details: {analysis['message']}\n"
                            f"Recommendation: {analysis['recommendation']}"
                        )
                    )
                    notification["history_saved"] = True

                except Exception:
                    logger.exception(
                        "SNS notification failed for trip %s",
                        trip_id
                    )
                    notification = {
                        "history_saved": True,
                        "email_sent": False,
                        "message": "Risk updated, but SNS notification failed."
                    }

            else:
                notification = {
                    "history_saved": True,
                    "email_sent": False
                }

        return response(200, {
            "trip_id": trip_id,
            "first_train": first_train,
            "second_train": second_train,
            "connection_analysis": analysis,
            "notification": notification,
            "data_source": "DEMO"
        })

    except (ValueError, TypeError, json.JSONDecodeError) as error:
        return response(400, {"error": str(error)})

    except Exception:
        logger.exception("Check trip failed")
        return response(500, {
            "error": "Unable to check trip."
        })
