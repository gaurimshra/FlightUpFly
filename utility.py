

def normalize(value, min_val, max_val, reverse=False):
    if max_val == min_val:
        return 1.0

    score = (value - min_val) / (max_val - min_val)

    return 1 - score if reverse else score


def departure_score(departure, preference):

    hour = int(departure.split(":")[0])

    if preference == "Any":
        return 1.0

    ranges = {
        "Morning": range(5, 12),
        "Afternoon": range(12, 17),
        "Evening": range(17, 23),
        "Night": list(range(23, 24)) + list(range(0, 5))
    }

    return float(hour in ranges[preference])


def calculate_utility(flight, flights, weights, preference):

    prices = [f["price"] for f in flights]
    durations = [f["duration"] for f in flights]

    scores = {
        "price": normalize(
            flight["price"],
            min(prices),
            max(prices),
            reverse=True
        ),

        "duration": normalize(
            flight["duration"],
            min(durations),
            max(durations),
            reverse=True
        ),

        "rating": flight["rating"] / 5,

        "departure": departure_score(
            flight["departure"],
            preference
        )
    }

    total_weight = sum(weights.values())

    if total_weight <= 0:
        raise ValueError("At least one weight must be positive.")

    normalized_weights = {
        key: value / total_weight
        for key, value in weights.items()
    }

    # Calculate each factor's contribution
    contributions = {
        key: scores[key] * normalized_weights[key]
        for key in scores
    }

    utility = sum(contributions.values())

    return {
        "utility": round(utility, 4),
        "scores": scores,
        "weights": normalized_weights,
        "contributions": contributions
    }
