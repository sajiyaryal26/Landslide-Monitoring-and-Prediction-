import math


def calculate_distance(lat1, lon1, lat2, lon2):
    earth_radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c


def find_nearby_incidents(user_lat, user_lon, incidents, radius=20):
    nearby = []

    for incident in incidents:
        try:
            lat = float(incident.get("latitude"))
            lon = float(incident.get("longitude"))

            distance = calculate_distance(
                user_lat, user_lon, lat, lon
            )

            if distance <= radius:
                item = incident.copy()
                item["distance_km"] = round(distance, 2)
                nearby.append(item)

        except (TypeError, ValueError):
            continue

    return sorted(nearby, key=lambda x: x["distance_km"])


def get_nearby_reports(user_lat, user_lon, radius=20):
    from firebase_manager import read_data

    data = read_data()

    if not data:
        return []

    incidents = []

    for report_id, report in data.items():
        if not isinstance(report, dict):
            continue

        if report.get("status") != "Verified":
            continue

        incidents.append(report)

    return find_nearby_incidents(
        user_lat, user_lon, incidents, radius
    )
