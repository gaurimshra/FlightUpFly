
import streamlit as st
import pandas as pd

from agent import analyze_flights
from nlp_agent import canonical_city, understand_request


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="FlightWise AI",
    page_icon="✈️",
    layout="wide"
)


# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #FF69B4;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #F8FAFC;
}

.subtitle {
    color: #FF69B4;
    font-size: 16px;
}

.hero {
    background: linear-gradient(
        120deg, #172554, #1E3A8A, #312E81
    );
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #FF69B4;
}

.result-card {
    background: #172033;
    border: 1px solid #334155;
    padding: 22px;
    border-radius: 15px;
    margin-bottom: 15px;
}

.score {
    color: #34D399;
    font-size: 25px;
    font-weight: bold;
}

.small-text {
    color: #FF69B4;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: #172033;
    padding: 15px;
    border-radius: 12px;
}

.stButton button {
    background: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 45px;
    font-weight: bold;
}

.stButton button:hover {
    background: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# HEADER
# -------------------------------

st.markdown("""
<div class="hero">

<h1> FlightUpFly </h1>

<p>
Your intelligent travel companion.
Find the flight that actually fits your preferences.
</p>

</div>
""", unsafe_allow_html=True)


# -------------------------------
# LOAD DATA
# -------------------------------

df = pd.read_csv("flights.csv")

cities = sorted(set(df["source"]) | set(df["destination"]))


# -------------------------------
# USER INPUT
# -------------------------------

st.subheader("Where do you want to fly?")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "From",
        cities,
        index=cities.index("Delhi") if "Delhi" in cities else 0
    )

with col2:
    destinations = [c for c in cities if c != source]

    destination = st.selectbox(
        "To",
        destinations,
        index=destinations.index("Mumbai")
        if "Mumbai" in destinations else 0
    )


col3, col4, col5 = st.columns(3)

with col3:
    budget = st.slider(
        "Maximum budget (₹)",
        min_value=1000,
        max_value=20000,
        value=8000,
        step=500
    )

with col4:
    max_layovers = st.selectbox(
        "Maximum layovers",
        [0, 1, 2],
        index=1
    )

with col5:
    preference = st.selectbox(
        "Departure preference",
        ["Any", "Morning", "Afternoon", "Evening", "Night"]
    )


# -------------------------------
# AI PREFERENCE WEIGHTS
# -------------------------------

with st.expander("⚙️ Customize AI preferences", expanded=True):

    st.caption(
        "Adjust how much importance the agent gives to each factor."
    )

    w1, w2 = st.columns(2)

    with w1:
        price_weight = st.slider(
            "Price importance",
            0, 100, 40
        )

        duration_weight = st.slider(
            "Travel duration importance",
            0, 100, 25
        )

    with w2:
        rating_weight = st.slider(
            "Airline rating importance",
            0, 100, 20
        )

        departure_weight = st.slider(
            "Departure time importance",
            0, 100, 15
        )


weights = {
    "price": price_weight,
    "duration": duration_weight,
    "rating": rating_weight,
    "departure": departure_weight
}


# -------------------------------
# SEARCH BUTTON
# -------------------------------




# --------------------------------
# RUN THE AI AGENT
# --------------------------------

if st.button("🔍 Find My Best Flight", width="stretch"):

    if sum(weights.values()) == 0:
        st.error("Please select at least one positive preference weight.")

    else:

        analysis = analyze_flights(
            source=source,
            destination=destination,
            budget=budget,
            max_layovers=max_layovers,
            weights=weights,
            preference=preference
        )

        st.session_state["analysis"] = analysis


# --------------------------------
# DISPLAY AI DECISION
# --------------------------------

if "analysis" in st.session_state:

    analysis = st.session_state["analysis"]

    results = analysis["suitable_flights"]

    st.divider()
    st.header("🤖 AI Decision Intelligence")

    # Summary metrics
    c1, c2, c3 = st.columns(3)

    c1.metric("Flights analyzed", analysis["total"])
    c2.metric("Eligible flights", analysis["eligible"])
    c3.metric("Rejected flights", analysis["rejected"])

    st.caption(
        "Rejected flights can have more than one constraint violation."
    )

    # No results
    if not results:

        st.warning(
            "No flights satisfy your constraints. "
            "Try increasing your budget or allowing more layovers."
        )

    else:

        best = results[0]

        # BEST FLIGHT
        st.subheader("🏆 Best Match")

        st.markdown(
            f"""
            <div class="result-card">
                <div class="small-text">AI SELECTED FLIGHT</div>
                <h2>{best['airline']}</h2>
                <div class="score">₹{best['price']:,}</div>
                <p>
                    {best['source']} → {best['destination']}
                </p>
                <p>
                    ✈️ {best['duration']} minutes
                    &nbsp; ⭐ {best['rating']}/5
                    &nbsp; 🕒 {best['departure']}
                </p>
                <div class="score">
                    Utility: {best['utility']:.4f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # UTILITY EXPLANATION
        st.subheader("🧠 Why did the AI select this flight?")

        scores = best["score_breakdown"]
        contributions = best["contributions"]
        normalized_weights = best["normalized_weights"]

        labels = {
            "price": "Price suitability",
            "duration": "Duration suitability",
            "rating": "Airline rating",
            "departure": "Departure preference"
        }

        for key, label in labels.items():

            st.write(
                f"**{label}** — "
                f"Score: {scores[key]:.2f} | "
                f"Weight: {normalized_weights[key]:.0%} | "
                f"Contribution: {contributions[key]:.4f}"
            )

            st.progress(scores[key])

        st.info(
            f"The agent selected {best['airline']} because it "
            f"achieved the highest utility score among "
            f"{analysis['eligible']} eligible flights."
        )

        # TOP THREE COMPARISON
        st.subheader("📊 Compare Top 3 Flights")

        top_flights = results[:3]

        comparison = pd.DataFrame([
            {
                "Airline": f["airline"],
                "Price": f["price"],
                "Duration": f["duration"],
                "Rating": f["rating"],
                "Departure": f["departure"],
                "Layovers": f["layovers"],
                "Utility": f["utility"]
            }
            for f in top_flights
        ])

        st.dataframe(
            comparison,
            hide_index=True
        )

        chart_df = comparison.set_index("Airline")["Utility"]

        st.bar_chart(chart_df)

        # REJECTED FLIGHTS
        st.subheader("🚫 Constraint Analysis")

        if analysis["rejected_flights"]:

            rejected_df = pd.DataFrame([
                {
                    "Flight ID": f["flight_id"],
                    "Airline": f["airline"],
                    "Price": f["price"],
                    "Layovers": f["layovers"],
                    "Rejected because": ", ".join(
                        f["rejection_reasons"]
                    )
                }
                for f in analysis["rejected_flights"]
            ])

            st.dataframe(
                rejected_df,
                hide_index=True
            )

        else:
            st.success("No flights were rejected by your constraints.")

        # ALL ELIGIBLE FLIGHTS
        with st.expander("View all eligible flights"):

            all_results = pd.DataFrame([
                {
                    "Flight ID": f["flight_id"],
                    "Airline": f["airline"],
                    "Price": f["price"],
                    "Duration": f["duration"],
                    "Rating": f["rating"],
                    "Departure": f["departure"],
                    "Layovers": f["layovers"],
                    "Utility": f["utility"]
                }
                for f in results
            ])

            st.dataframe(
                all_results,
                hide_index=True
            )

        st.caption(
            "All flight information is simulated demonstration data."
        )

# --------------------------------
# CONVERSATIONAL FLIGHT SEARCH
# --------------------------------

st.divider()
st.subheader("Conversational flight assistant")
st.caption(
    "Describe a flight in your own words, change a previous search, or ask how the app works."
)

st.session_state.setdefault("chat_messages", [])
st.session_state.setdefault("chat_request", {})

for message in st.session_state["chat_messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input(
    "For example: Delhi to Mumbai under ₹8,000, morning, no layovers",
    key="flight_chat_input",
):
    st.session_state["chat_messages"].append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Understanding your request..."):
                request = understand_request(
                    prompt,
                    previous_request=st.session_state["chat_request"],
                    cities=cities,
                )

                if request.intent == "help":
                    assistant_reply = request.reply
                else:
                    source = canonical_city(request.source, cities)
                    destination = canonical_city(request.destination, cities)

                    if request.source and not source:
                        assistant_reply = (
                            f"I couldn't find {request.source!r} in this demo's city list. "
                            f"Available cities: {', '.join(cities)}."
                        )
                    elif request.destination and not destination:
                        assistant_reply = (
                            f"I couldn't find {request.destination!r} in this demo's city list. "
                            f"Available cities: {', '.join(cities)}."
                        )
                    else:
                        request.source = source
                        request.destination = destination
                        st.session_state["chat_request"] = request.model_dump(
                            exclude={"intent", "reply"}
                        )

                        if not source or not destination:
                            assistant_reply = request.reply or (
                                "Which city are you flying from and where would you like to go?"
                            )
                        else:
                            analysis = analyze_flights(
                                source=source,
                                destination=destination,
                                budget=request.budget,
                                max_layovers=request.max_layovers,
                                weights=request.weights.model_dump(),
                                preference=request.preference,
                            )
                            st.session_state["analysis"] = analysis

                            if not analysis["total"]:
                                assistant_reply = (
                                    f"I couldn't find {source} to {destination} in the demo data."
                                )
                            elif not analysis["suitable_flights"]:
                                assistant_reply = (
                                    f"I found flights from {source} to {destination}, "
                                    "but none meet your budget and layover limits. "
                                    "Try changing either constraint."
                                )
                            else:
                                best = analysis["suitable_flights"][0]
                                assistant_reply = (
                                    f"I found {analysis['eligible']} matching flights. "
                                    f"Your best match is {best['airline']} at "
                                    f"₹{best['price']:,}, departing at {best['departure']} "
                                    f"({best['duration']} minutes, {best['layovers']} layovers). "
                                    "The ranked results are shown above. Flight data is simulated."
                                )
        except RuntimeError as exc:
            assistant_reply = str(exc)
            st.error(assistant_reply)

        st.markdown(assistant_reply)

    st.session_state["chat_messages"].append(
        {"role": "assistant", "content": assistant_reply}
    )
    st.rerun()

