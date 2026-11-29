# ✈️ FlighUpFly
### Intelligent Flight Booking Assistant Using a Utility-Based Agent

FlightUpFly is a Python-based intelligent flight recommendation system that helps users find the most suitable flight according to their budget, travel preferences, airline ratings, flight duration, and maximum permitted layovers.

Instead of simply displaying available flights, FlightUpFly AI evaluates different flight options, calculates a utility score for each eligible flight, and ranks them to recommend the most suitable option.

The project demonstrates how an **intelligent agent using a utility-based decision-making approach** can make rational decisions when multiple alternatives and competing preferences exist.

---

## 1. Problem Statement

Choosing a flight can be difficult because users need to consider multiple factors:

- Ticket price
- Flight duration
- Airline ratings
- Departure time
- Number of layovers
- Personal preferences and budget limitations

A flight with the lowest price might have a longer duration. Another flight might be faster but more expensive.

A simple search system displays flights, but it does not necessarily identify which flight provides the best overall value for a particular user.

FlightWise AI addresses this problem by using a utility-based intelligent agent to evaluate and rank flight alternatives.

## 2. Project Objectives

1. Allow users to search flights between different cities.
2. Filter flights according to budget and maximum layovers.
3. Evaluate flights using multiple preference criteria.
4. Calculate a utility score for every eligible flight.
5. Rank flights based on their utility scores.
6. Recommend the highest-scoring flight.
7. Explain the recommendation through individual criterion scores.
8. Provide an interactive dashboard for searching and comparing flights.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Dataset loading and processing |
| CSV | Flight dataset storage |
| Matplotlib | Data visualization |

The current working version does not require an external AI API, API key, or internet connection for its recommendation logic.

## 4. Project Architecture

The project follows a modular architecture.

```text
                 USER
                   |
                   v
          STREAMLIT DASHBOARD
                app.py
                   |
                   v
           FLIGHT AGENT
               agent.py
                   |
          +--------+--------+
          |                 |
          v                 v
     FILTERING         UTILITY ENGINE
                       utility.py
          |                 |
          |                 v
          |          UTILITY SCORES
          |                 |
          +--------+--------+
                   |
                   v
             RANKING ENGINE
                   |
                   v
          BEST FLIGHT RECOMMENDATION
                   |
                   v
            RESULTS DASHBOARD
```

### Main Components

**1. User Interface — `app.py`**

- Accepts user preferences.
- Displays available cities.
- Collects budget and layover constraints.
- Collects preference weights.
- Displays recommendations and visualizations.

**2. Decision-Making Agent — `agent.py`**

- Reads flight information.
- Finds flights matching the selected route.
- Applies hard constraints.
- Separates eligible and rejected flights.
- Calls the utility calculation function.
- Sorts eligible flights by utility score.

**3. Utility Engine — `utility.py`**

- Normalizes numerical values.
- Calculates individual criterion scores.
- Applies user preference weights.
- Calculates the final utility score.

**4. Dataset — `flights.csv`**

Stores the flight information used by the application.

## 5. Dataset Description

The project uses a synthetic dataset containing 1,900 flight records across 20 Indian cities.

Each directed city-to-city route has five flight alternatives.

The dataset includes the following columns:

| Column | Description |
|---|---|
| flight_id | Unique flight identifier |
| airline | Airline operating the flight |
| source | Departure city |
| destination | Arrival city |
| price | Ticket price in INR |
| duration | Flight duration in minutes |
| rating | Airline rating |
| departure | Departure time |
| layovers | Number of intermediate stops |

**Important:** This is a simulated dataset created for educational purposes. It does not represent live airline schedules, ticket prices, or actual seat availability.

## 6. How the Utility-Based Agent Works

FlightUpFly AI uses a utility-based decision-making model.

A utility-based agent evaluates different possible actions and selects the action that provides the highest utility according to its preferences.

In this project, each flight represents a possible action.

The agent evaluates flights using four criteria:

1. Price
2. Duration
3. Airline rating
4. Departure time preference

### Utility Function

The final utility score is calculated using:

\[
U(F)=w_pP+w_dD+w_rR+w_tT
\]

Where:

- \(U(F)\) = Overall utility of flight F
- \(P\) = Normalized price score
- \(D\) = Normalized duration score
- \(R\) = Airline rating score
- \(T\) = Departure preference score
- \(w_p\) = Price weight
- \(w_d\) = Duration weight
- \(w_r\) = Rating weight
- \(w_t\) = Departure weight

All criterion scores are between 0 and 1.

The weights are normalized so that their sum equals 1.

### Understanding the Criteria

**Price:** Lower ticket prices receive higher scores.

**Duration:** Shorter flights receive higher scores.

**Rating:** Higher airline ratings receive higher scores. The rating is divided by 5 to normalize it.

**Departure:** A flight receives a score of 1 if it matches the selected departure period; otherwise, it receives 0. Selecting Any gives every flight a score of 1.

### Example

Suppose a user assigns these preference weights:

| Criterion | Weight |
|---|---:|
| Price | 8 |
| Duration | 3 |
| Rating | 5 |
| Departure | 4 |

Total weight = 20.

Normalized weights:

| Criterion | Normalized weight |
|---|---:|
| Price | 0.40 |
| Duration | 0.15 |
| Rating | 0.25 |
| Departure | 0.20 |

Suppose a flight receives these criterion scores:

| Criterion | Score |
|---|---:|
| Price | 0.90 |
| Duration | 0.70 |
| Rating | 0.80 |
| Departure | 1.00 |

Its utility becomes:

\[
U(F)=0.40(0.90)+0.15(0.70)+0.25(0.80)+0.20(1.00)
\]

\[
U(F)=0.865
\]

Therefore, its final utility score is 0.865.

The agent calculates this score for every eligible flight and recommends the flight with the highest score.

## 7. Hard Constraints and Soft Preferences

The system separates decision-making into two stages.

### Hard Constraints

These are mandatory conditions.

- Flight must match the selected source and destination.
- Price must not exceed the user's budget.
- Number of layovers must not exceed the user's limit.

Flights violating these constraints are rejected.

### Soft Preferences

These influence the ranking but do not automatically reject a flight.

- Lower ticket price
- Shorter duration
- Better airline rating
- Preferred departure time

This distinction allows the system to first identify acceptable flights and then determine which acceptable flight is the best choice.

## 8. Project Folder Structure

```text
FlightUpFly-AI/
│
├── app.py
│
├── agent.py
│
├── utility.py
│
├── flights.csv
│
├── requirements.txt
│
└── README.md
```

### File Responsibilities

- `app.py`: Streamlit dashboard and user interaction.
- `agent.py`: Flight filtering, utility evaluation, and ranking.
- `utility.py`: Utility calculation and normalization functions.
- `flights.csv`: Flight dataset.
- `requirements.txt`: Python dependencies.
- `README.md`: Project documentation.

## 9. Installation and Execution

### Step 1: Clone or download the project

Open the project folder in VS Code.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install streamlit pandas matplotlib
```

### Step 5: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 10. Features

- Interactive flight-search dashboard.
- Dynamic source and destination selection.
- Budget-based filtering.
- Layover-based filtering.
- Customizable preference weights.
- Utility-based flight ranking.
- Best-flight recommendation.
- Utility score breakdown.
- Comparison of multiple flight alternatives.
- Rejected-flight information.
- Visual representation of flight scores.

## 11. Advantages

- Makes decisions using multiple criteria.
- Supports different user preferences.
- Separates mandatory constraints from preferences.
- Provides explainable recommendations.
- Uses a modular and maintainable code structure.
- Does not depend on an external LLM or paid API.
- Can be extended with real flight APIs and conversational interfaces.

## 12. Limitations

- Uses synthetic flight data rather than live airline information.
- Does not book tickets or process payments.
- Does not check real-time seat availability.
- Departure preference is currently represented as a binary score.
- Utility scores depend on the candidate route's price and duration ranges.
- Airline ratings are sample dataset values.

## 13. Future Scope

Possible future improvements include:

1. Integration with real flight-data APIs.
2. Natural-language search using an LLM.
3. Conversational memory for follow-up requests.
4. More advanced departure-time scoring.
5. Multi-city and connecting-flight optimization.
6. Personalized preference learning.
7. Historical price analysis and fare prediction.
8. User accounts and saved searches.
9. Real-time notifications for price changes.
10. Actual flight-booking integration.

## 14. Conclusion

FlightUpFly AI demonstrates the application of utility-based intelligent agents in a practical decision-making problem.

By combining hard constraints, multiple evaluation criteria, normalized utility scores, and preference-based ranking, the system identifies flight alternatives that best match user requirements.

The project illustrates how intelligent agents can make rational and explainable decisions in situations where multiple competing factors must be considered.

---

**Project:** FlightUpFly AI  
**Domain:** Artificial Intelligence and Intelligent Agents  
**Agent Type:** Utility-Based Agent  
**Language:** Python  
**Interface:** Streamlit