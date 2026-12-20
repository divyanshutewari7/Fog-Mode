
from datetime import datetime, timezone


DEMO_TRAINS = {
    "12301": {
        "name": "Howrah Rajdhani Express",
        "source": "New Delhi",
        "destination": "Howrah",
        "stations": ["New Delhi", "Moradabad", "Bareilly", "Lucknow"],
        "delay_minutes": 15,
        "departure": "10:30"
    },
    "14217": {
        "name": "Unchahar Express",
        "source": "Prayagraj",
        "destination": "Chandigarh",
        "stations": ["Prayagraj", "Moradabad", "Lucknow", "Chandigarh"],
        "delay_minutes": 5,
        "departure": "14:00"
    },
    "DEMO-201": {
        "name": "Demo Chandigarh Express",
        "source": "Prayagraj",
        "destination": "Chandigarh",
        "stations": ["Prayagraj", "Moradabad", "Saharanpur", "Chandigarh"],
        "delay_minutes": 0,
        "departure": "15:30"
    },
    "DEMO-202": {
        "name": "Demo Himalayan Express",
        "source": "Moradabad",
        "destination": "Chandigarh",
        "stations": ["Moradabad", "Saharanpur", "Ambala", "Chandigarh"],
        "delay_minutes": 5,
        "departure": "17:45"
    },
    "DEMO-203": {
        "name": "Demo Intercity Express",
        "source": "Prayagraj",
        "destination": "Chandigarh",
        "stations": ["Prayagraj", "Lucknow", "Moradabad", "Chandigarh"],
        "delay_minutes": 10,
        "departure": "19:20"
    },
    "DEMO-204": {
        "name": "Demo Northern Express",
        "source": "Moradabad",
        "destination": "Chandigarh",
        "stations": ["Moradabad", "Ambala", "Chandigarh"],
        "delay_minutes": 0,
        "departure": "21:10"
    }
}


def get_train_data(train_number):
    train_number = str(train_number)
    train = DEMO_TRAINS.get(train_number)

    if not train:
        return {
            "train_number": train_number,
            "name": "Unknown Train",
            "source": None,
            "destination": None,
            "stations": [],
            "delay_minutes": None,
            "data_available": False,
            "last_updated": None
        }

    return {
        "train_number": train_number,
        "name": train["name"],
        "source": train["source"],
        "destination": train["destination"],
        "stations": train["stations"],
        "delay_minutes": train["delay_minutes"],
        "departure": train["departure"],
        "data_available": True,
        "last_updated": datetime.now(timezone.utc).isoformat()
    }


def find_alternative_trains(
    interchange_station,
    destination,
    exclude_train_numbers=None,
    limit=3
):
    if not interchange_station or not destination:
        return []

    excluded = {
        str(number)
        for number in (exclude_train_numbers or [])
    }

    station = str(interchange_station).strip().lower()
    destination = str(destination).strip().lower()

    alternatives = []

    for number, train in DEMO_TRAINS.items():

        if number in excluded:
            continue

        stops = [s.lower() for s in train["stations"]]

        if station not in stops:
            continue

        if train["destination"].lower() != destination:
            continue

        alternatives.append({
            "number": number,
            "trainNumber": number,
            "name": train["name"],
            "departure": train["departure"],
            "scheduledDeparture": train["departure"],
            "source": train["source"],
            "destination": train["destination"],
            "delay_minutes": train["delay_minutes"],
            "data_type": "DEMO"
        })

    alternatives.sort(key=lambda item: item["departure"])

    return alternatives[:limit]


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

    station = str(station).strip().lower()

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
