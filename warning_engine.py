def generate_warning(nearby_incidents):
    if not nearby_incidents:
        return {
            "level": "No nearby reports",
            "message": "No reported landslides found within the selected search radius."
        }

    nearest = nearby_incidents[0]
    distance = nearest["distance_km"]

    if distance <= 5:
        level = "High proximity alert"
        message = "A reported landslide is very close to your location. Follow local authority guidance."

    elif distance <= 10:
        level = "Caution"
        message = "A reported landslide is within 10 km of your location. Stay alert."

    else:
        level = "Informational"
        message = "Reported landslides were found nearby. Stay informed."

    return {
        "level": level,
        "message": message,
        "nearest_distance": distance
    }
