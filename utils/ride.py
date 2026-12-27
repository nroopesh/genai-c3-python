def calculate_fare(distance, base_fare, per_km):
    fare = base_fare + (distance * per_km)
    return fare

def get_traffic_multiplier(traffic_condition):
    if traffic_condition == "high":
        return 1.5
    elif traffic_condition == "medium":
        return 1.2
    else:
        return 1.0
