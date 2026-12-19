from app.database import add_notification

def create_notification(trip_id, analysis):
    risk_level = analysis.get("risk_level", "UNCERTAIN")

    messages = {
        "MISSED": "Your connection may already be missed. Check alternatives.",
        "HIGH": "High connection risk detected. Keep an alternative ready.",
        "MEDIUM": "Your connection has moderate risk. Monitor train updates.",
        "LOW": "Your connection currently appears feasible.",
        "UNCERTAIN": "Train information is unavailable or outdated."
    }

    message = messages.get(
        risk_level,
        "Your connection status has changed."
    )

    add_notification(
        trip_id=trip_id,
        message=message,
        risk_level=risk_level
    )

    return {
        "created": True,
        "message": message,
        "risk_level": risk_level
    }