


import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field
import time
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


# Fixed structure instead of an unrestricted dictionary
class PreferenceWeights(BaseModel):
    price: float = Field(description="Importance of low ticket price")
    duration: float = Field(description="Importance of shorter flight duration")
    rating: float = Field(description="Importance of airline rating")
    departure: float = Field(description="Importance of preferred departure time")


class FlightRequest(BaseModel):
    source: str = Field(description="Departure city")
    destination: str = Field(description="Arrival city")
    budget: int = Field(description="Maximum budget in INR")
    max_layovers: int = Field(description="Maximum permitted layovers")

    preference: Literal[
        "Any", "Morning", "Afternoon", "Evening", "Night"
    ]

    weights: PreferenceWeights



def understand_request(user_message: str) -> FlightRequest:

    models_to_try = [
        "gemini-3.8-flash",
        "gemini-3.1-flash-lite"
    ]

    last_error = None

    for model in models_to_try:

        # Try each model up to 3 times
        for attempt in range(3):

            try:
                print(
                    f"Trying {model}, attempt {attempt + 1}/3"
                )

                response = client.models.generate_content(
                    model=model,
                    contents=user_message,
                    config={
                        "system_instruction": """
                        You are the language-understanding component
                        of FlightWise AI.

                        Extract flight-search requirements.

                        Do not recommend or rank flights.
                        Do not invent cities or preferences.

                        Defaults:
                        - budget: 20000 INR
                        - max_layovers: 2
                        - preference: Any
                        - price weight: 4
                        - duration weight: 2
                        - rating weight: 2
                        - departure weight: 1

                        All weights must be between 0 and 10.
                        """,
                        "response_mime_type": "application/json",
                        "response_schema": FlightRequest,
                    },
                )

                if response.parsed is None:
                    raise ValueError(
                        "Gemini returned an empty response."
                    )

                print(f"Success using {model}")
                return response.parsed

            except errors.ServerError as e:

                last_error = e

                # Retry only temporary server errors
                if getattr(e, "code", None) == 503:

                    if attempt < 2:
                        wait_time = 2 ** (attempt + 1)

                        print(
                            f"Model overloaded. "
                            f"Retrying in {wait_time} seconds..."
                        )

                        time.sleep(wait_time)
                        continue

                    # All retries for this model failed
                    break

                # Other server errors should not be hidden
                raise

            except Exception:
                raise

    raise RuntimeError(
        "FlightWise AI could not contact its AI models. "
        "Please try again later. Last error: "
        f"{last_error}"
    )
