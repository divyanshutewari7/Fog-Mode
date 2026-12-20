
from datetime import datetime, timezone
import math


def _result(
    risk_level,
    risk_score=None,
    buffer_minutes=None,
    transfer_minutes=None,
    oldest_update_age_minutes=None,
    message="",
    recommendation=""
):
    return {
        "risk_level": risk_level,
        "risk_score": risk_score,
        "buffer_minutes": buffer_minutes,
        "transfer_minutes": transfer_minutes,
        "oldest_update_age_minutes": oldest_update_age_minutes,
        "message": message,
        "recommendation": recommendation,
        "alternative_trains": [],
        "calculation_type": "SIMPLIFIED_DEMO_ESTIMATE"
    }


def _parse_timestamp(value):
    if not isinstance(value, str):
        raise ValueError("Timestamp must be a string.")

    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    return parsed.astimezone(timezone.utc)


def calculate_risk(
    first_train,
    second_train,
    transfer_minutes,
    stale_after_minutes=15
):
    if (
        isinstance(transfer_minutes, bool)
        or not isinstance(transfer_minutes, (int, float))
        or not math.isfinite(transfer_minutes)
        or transfer_minutes < 0
    ):
        raise ValueError("Invalid transfer_minutes.")

    if (
        isinstance(stale_after_minutes, bool)
        or not isinstance(stale_after_minutes, (int, float))
        or not math.isfinite(stale_after_minutes)
        or stale_after_minutes < 0
    ):
        raise ValueError("Invalid stale_after_minutes.")

    if not isinstance(first_train, dict) or not isinstance(second_train, dict):
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            message="Invalid train data.",
            recommendation="Verify both train records."
        )

    first_delay = first_train.get("delay_minutes")
    second_delay = second_train.get("delay_minutes")

    if first_delay is None or second_delay is None:
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            message="Train data is unavailable.",
            recommendation="Check official railway information."
        )

    for delay in (first_delay, second_delay):
        if (
            isinstance(delay, bool)
            or not isinstance(delay, (int, float))
            or not math.isfinite(delay)
        ):
            return _result(
                "UNCERTAIN",
                transfer_minutes=transfer_minutes,
                message="Invalid train delay data.",
                recommendation="Verify train delay values."
            )

    first_update = first_train.get("last_updated")
    second_update = second_train.get("last_updated")

    if not first_update or not second_update:
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            message="Train update timestamps are missing.",
            recommendation="Verify train updates."
        )

    try:
        now = datetime.now(timezone.utc)

        first_time = _parse_timestamp(first_update)
        second_time = _parse_timestamp(second_update)

        first_age = (now - first_time).total_seconds() / 60
        second_age = (now - second_time).total_seconds() / 60

    except (ValueError, TypeError, OverflowError):
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            message="Invalid train update timestamp.",
            recommendation="Verify train status manually."
        )

    if first_age < -1 or second_age < -1:
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            message="Train update timestamp is in the future.",
            recommendation="Wait for a valid update."
        )

    oldest_age = max(first_age, second_age)

    if oldest_age > stale_after_minutes:
        return _result(
            "UNCERTAIN",
            transfer_minutes=transfer_minutes,
            oldest_update_age_minutes=round(oldest_age, 2),
            message="Train information is outdated.",
            recommendation="Wait for fresh train information."
        )

    buffer = transfer_minutes - first_delay - second_delay

    if buffer <= 0:
        level, score = "MISSED", 95
        recommendation = "Look for an alternative connection."

    elif buffer <= 10:
        level, score = "HIGH", 80
        recommendation = "Connection is risky. Keep an alternative ready."

    elif buffer <= 25:
        level, score = "MEDIUM", 55
        recommendation = "Monitor both trains closely."

    else:
        level, score = "LOW", 20
        recommendation = "Connection currently appears feasible."

    return _result(
        risk_level=level,
        risk_score=score,
        buffer_minutes=buffer,
        transfer_minutes=transfer_minutes,
        oldest_update_age_minutes=round(oldest_age, 2),
        message=f"Estimated remaining connection buffer: {buffer} minutes.",
        recommendation=recommendation
    )
