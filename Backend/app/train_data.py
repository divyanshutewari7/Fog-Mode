from datetime import datetime, timedelta, timezone

DEMO_TRAINS = {
    "12301": {
        "name": "Howrah Rajdhani Express",
        "source": "New Delhi",
        "destination": "Howrah",
        "stations": ["New Delhi", "Moradabad", "Bareilly", "Lucknow"],
        "delay_minutes": 15
    },
    "14217": {
        "name": "Unchahar Express",
        "source": "Prayagraj",
        "destination": "Chandigarh",
        "stations": ["Prayagraj", "Moradabad", "Lucknow", "Chandigarh"],
        "delay_minutes": 5
    }
}


def get_train_data(train_number):
    train = DEMO_TRAINS.get(str(train_number))

    if not train:
        return {
            "train_number": str(train_number),
            "name": "Unknown Train",
            "source": None,
            "destination": None,
            "stations": [],
            "delay_minutes": None,
            "data_available": False,
            "last_updated": None
        }

    now = datetime.now(timezone.utc)

    return {
        "train_number": str(train_number),
        "name": train["name"],
        "source": train["source"],
        "destination": train["destination"],
        "stations": train["stations"],
        "delay_minutes": train["delay_minutes"],
        "data_available": True,
        "last_updated": now.isoformat()
    }


def validate_connection(first_train, second_train, station):
    first = get_train_data(first_train)
    second = get_train_data(second_train)

    if not first["data_available"] or not second["data_available"]:
        return {
            "valid": False,
            "message": "Demo data unavailable for one or both trains"
        }

    first_stops = [s.lower() for s in first["stations"]]
    second_stops = [s.lower() for s in second["stations"]]

    station = station.lower()

    if station not in first_stops:
        return {
            "valid": False,
            "message": "First train does not stop at interchange station"
        }

    if station not in second_stops:
        return {
            "valid": False,
            "message": "Second train does not stop at interchange station"
        }

    return {
        "valid": True,
        "message": "Interchange station found in both demo routes"
    }