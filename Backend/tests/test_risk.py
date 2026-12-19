
from datetime import datetime, timedelta, timezone

import pytest

from app.risk import calculate_risk


def make_train(**overrides):
    now = datetime.now(timezone.utc)

    train = {
        "delay_minutes": 0,
        "last_updated": now.isoformat(),
    }

    train.update(overrides)
    return train


def test_calculate_risk_returns_dictionary():
    result = calculate_risk(
        make_train(),
        make_train(),
        transfer_minutes=40,
    )

    assert isinstance(result, dict)


def test_result_contains_required_fields():
    result = calculate_risk(
        make_train(),
        make_train(),
        transfer_minutes=40,
    )

    required_fields = [
        "risk_level",
        "risk_score",
        "buffer_minutes",
        "transfer_minutes",
        "oldest_update_age_minutes",
        "message",
        "recommendation",
        "calculation_type",
    ]

    for field in required_fields:
        assert field in result


def test_risk_status_is_valid():
    result = calculate_risk(
        make_train(),
        make_train(),
        transfer_minutes=40,
    )

    valid_statuses = ["MISSED", "UNCERTAIN", "HIGH", "MEDIUM", "LOW"]

    assert result["risk_level"] in valid_statuses


def test_negative_transfer_time_is_rejected():
    with pytest.raises(ValueError):
        calculate_risk(
            make_train(),
            make_train(),
            transfer_minutes=-10,
        )


def test_stale_train_data_returns_uncertain():
    old_time = (
        datetime.now(timezone.utc) - timedelta(minutes=60)
    ).isoformat()

    result = calculate_risk(
        make_train(last_updated=old_time),
        make_train(last_updated=old_time),
        transfer_minutes=40,
    )

    assert result["risk_level"] == "UNCERTAIN"


def test_invalid_timestamp_returns_uncertain():
    result = calculate_risk(
        make_train(last_updated="invalid-date"),
        make_train(),
        transfer_minutes=40,
    )

    assert result["risk_level"] == "UNCERTAIN"


def test_zero_buffer_means_missed():
    result = calculate_risk(
        make_train(delay_minutes=20),
        make_train(delay_minutes=20),
        transfer_minutes=40,
    )

    assert result["buffer_minutes"] == 0
    assert result["risk_level"] == "MISSED"


def test_high_risk_connection():
    result = calculate_risk(
        make_train(delay_minutes=15),
        make_train(delay_minutes=10),
        transfer_minutes=30,
    )

    assert result["buffer_minutes"] == 5
    assert result["risk_level"] == "HIGH"


def test_medium_risk_connection():
    result = calculate_risk(
        make_train(delay_minutes=10),
        make_train(delay_minutes=5),
        transfer_minutes=35,
    )

    assert result["buffer_minutes"] == 20
    assert result["risk_level"] == "MEDIUM"


def test_low_risk_connection():
    result = calculate_risk(
        make_train(delay_minutes=5),
        make_train(delay_minutes=5),
        transfer_minutes=60,
    )

    assert result["buffer_minutes"] == 50
    assert result["risk_level"] == "LOW"
