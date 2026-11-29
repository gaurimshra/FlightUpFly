

import pandas as pd
from utility import calculate_utility


def analyze_flights(
    source,
    destination,
    budget,
    max_layovers,
    weights,
    preference="Any"
):

    df = pd.read_csv("flights.csv")

    flights = df.to_dict(orient="records")

    # Find all flights for the requested route
    route_flights = [
        f for f in flights
        if f["source"].lower() == source.lower()
        and f["destination"].lower() == destination.lower()
    ]

    suitable_flights = []
    rejected_flights = []

    # Analyze constraints
    for flight in route_flights:

        reasons = []

        if flight["price"] > budget:
            reasons.append("Exceeds budget")

        if flight["layovers"] > max_layovers:
            reasons.append("Too many layovers")

        if reasons:
            flight["rejection_reasons"] = reasons
            rejected_flights.append(flight)

        else:
            suitable_flights.append(flight)

    # Calculate utility for eligible flights
    for flight in suitable_flights:

        result = calculate_utility(
            flight,
            route_flights,
            weights,
            preference
        )

        flight["utility"] = result["utility"]
        flight["score_breakdown"] = result["scores"]
        flight["normalized_weights"] = result["weights"]
        flight["contributions"] = result["contributions"]

    # Rank candidates
    suitable_flights.sort(
        key=lambda x: x["utility"],
        reverse=True
    )

    return {
        "route_flights": route_flights,
        "suitable_flights": suitable_flights,
        "rejected_flights": rejected_flights,
        "total": len(route_flights),
        "eligible": len(suitable_flights),
        "rejected": len(rejected_flights)
    }


# Backward-compatible function
def recommend_flights(
    source,
    destination,
    budget,
    max_layovers,
    weights,
    preference="Any"
):

    result = analyze_flights(
        source,
        destination,
        budget,
        max_layovers,
        weights,
        preference
    )

    return result["suitable_flights"]
