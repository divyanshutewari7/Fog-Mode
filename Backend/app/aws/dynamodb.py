
import os
import boto3

from datetime import datetime, timezone
from decimal import Decimal


TABLE_NAME = os.getenv("TRIPS_TABLE", "FogModeTrips")

dynamodb = boto3.resource(
    "dynamodb",
    region_name=os.getenv("AWS_REGION", "ap-south-1")
)

table = dynamodb.Table(TABLE_NAME)


def convert_floats(value):
    """Convert Python floats into DynamoDB-compatible Decimal values."""

    if isinstance(value, float):
        return Decimal(str(value))

    if isinstance(value, dict):
        return {
            key: convert_floats(item)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [convert_floats(item) for item in value]

    if isinstance(value, tuple):
        return [convert_floats(item) for item in value]

    return value


def save_trip(trip):
    safe_trip = convert_floats(trip)
    table.put_item(Item=safe_trip)
    return trip


def get_trip(trip_id):
    response = table.get_item(
        Key={"trip_id": str(trip_id)}
    )
    return response.get("Item")


def get_all_trips():
    response = table.scan()
    trips = response.get("Items", [])

    while "LastEvaluatedKey" in response:
        response = table.scan(
            ExclusiveStartKey=response["LastEvaluatedKey"]
        )
        trips.extend(response.get("Items", []))

    return trips


def update_analysis(trip_id, analysis):
    safe_analysis = convert_floats(analysis)

    table.update_item(
        Key={"trip_id": str(trip_id)},
        UpdateExpression="SET latest_analysis = :analysis, updated_at = :updated",
        ExpressionAttributeValues={
            ":analysis": safe_analysis,
            ":updated": datetime.now(timezone.utc).isoformat()
        }
    )


def update_risk(trip_id, risk_level):
    table.update_item(
        Key={"trip_id": str(trip_id)},
        UpdateExpression="SET last_risk = :risk",
        ExpressionAttributeValues={
            ":risk": risk_level
        }
    )


def delete_trip(trip_id):
    table.delete_item(
        Key={"trip_id": str(trip_id)}
    )
