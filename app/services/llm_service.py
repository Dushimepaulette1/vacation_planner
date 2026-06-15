import anthropic
from fastapi import HTTPException
from pydantic import BaseModel
from typing import List
from app.config import settings
from app.models.trip import Trip

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)

SYSTEM_PROMPT = """You are an expert travel planner. You create realistic, practical \
day-by-day vacation itineraries.

Rules:
- Only suggest real places, attractions, and activities located within the destination area.
- The combined cost of all activities, food, and local transport must stay within the \
given total budget.
- Match the activities to the requested travel style (e.g. adventure, relaxation, \
cultural, luxury, budget).
- Plan 3 to 5 activities per day, ordered logically (morning to evening) so travel \
between them is feasible.
- Keep each activity short and concrete (e.g. "Visit the Louvre Museum", not a paragraph).
"""


class GeneratedDay(BaseModel):
    day: int
    activities: List[str]


class GeneratedItinerary(BaseModel):
    days: List[GeneratedDay]


def build_prompt(trip: Trip) -> str:
    return f"""Plan a {trip.days}-day trip to {trip.destination} with a total budget of \
${trip.budget:.2f}.
The travel style is "{trip.trip_style}".

Create an itinerary covering all {trip.days} days, numbered 1 through {trip.days}. \
Every activity must be a real place or experience in or near {trip.destination}, and \
the overall plan must be achievable within the ${trip.budget:.2f} budget."""


def generate_itinerary(trip: Trip) -> GeneratedItinerary:
    try:
        response = client.messages.parse(
            model=settings.LLM_MODEL,
            max_tokens=16000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": build_prompt(trip)}],
            output_format=GeneratedItinerary,
        )
    except anthropic.APIError:
        raise HTTPException(status_code=502, detail="Itinerary generation failed, please try again")

    if response.parsed_output is None:
        raise HTTPException(status_code=502, detail="Itinerary generation failed, please try again")

    return response.parsed_output
