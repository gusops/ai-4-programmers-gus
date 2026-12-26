import re

from pydantic import BaseModel, Field, ValidationError

from common.runtime import ActivityError, run
from week_5.structured import generate

CLOCK = r"^([01][0-9]|2[0-3]):[0-5][0-9]$"


class Destination(BaseModel):
    city: str = Field(min_length=1)


class FlightInfo(BaseModel):
    airline: str = Field(min_length=1)
    flight_number: str = Field(min_length=1)
    departure_time: str = Field(pattern=CLOCK)
    arrival_time: str = Field(pattern=CLOCK)


class Itinerary(BaseModel):
    daily_activities: list[list[str]] = Field(min_length=3, max_length=3)


def read_value(prompt, valid=bool, hint="Enter a nonempty value."):
    while True:
        try:
            value = input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            raise ActivityError("Trip planning cancelled. No new plan saved.") from None
        if valid(value):
            return value
        print(hint)


def confirm(label):
    choice = read_value(f"Use this {label}? (y/n) ",
                        lambda s: s.lower() in ("y", "n"), "Enter y or n.")
    return choice.lower() == "y"


def city(prompt):
    return read_value(prompt, lambda s: any(c.isalpha() for c in s), "Enter a city name.")


def flight_time(label):
    return read_value(f"{label} (HH:MM): ", lambda s: re.fullmatch(CLOCK, s),
                      "Use a 24-hour time such as 09:30.")


def manual_itinerary():
    days = []
    for day in range(1, 4):
        while True:
            text = read_value(f"Day {day} - enter 2 or 3 activities separated by semicolons: ")
            activities = [item.strip() for item in text.split(";")]
            if len(activities) in (2, 3) and all(activities):
                days.append(activities)
                break
            print("Enter two or three nonempty activities.")
    return Itinerary(daily_activities=days)


def plan_trip():
    print("Practice trip planner. Flights are fictional. Nothing will be booked.")
    destination = generate("destination", "Suggest a city for a three-day cultural trip.",
                           "Return the city and country.", Destination).city
    print(f"Suggested destination: {destination}")
    if not confirm("destination"):
        destination = city("Preferred destination: ")
    departure = city("Departure city: ")

    flight = generate("flight", "Invent a fictional flight with local times in HH:MM format.",
                      f"From {departure} to {destination}", FlightInfo)
    print(f"Fictional flight: {flight.airline} {flight.flight_number}, "
          f"{flight.departure_time} to {flight.arrival_time}")
    if not confirm("flight"):
        flight = FlightInfo(
            airline=read_value("Airline: "), flight_number=read_value("Flight number: "),
            departure_time=flight_time("Departure"), arrival_time=flight_time("Arrival"),
        )

    itinerary = generate("itinerary", "Plan three days with two or three short activities "
                         "per day. Start day one after arrival.",
                         f"{destination}, arriving at {flight.arrival_time}", Itinerary)
    for day, activities in enumerate(itinerary.daily_activities, 1):
        print(f"Day {day}: " + " / ".join(activities))
    if not confirm("itinerary"):
        itinerary = manual_itinerary()

    return {
        "departure_city": departure, "destination": destination,
        "flight_info": flight.model_dump(), "fictional_flight": True,
        "itinerary": itinerary.model_dump(),
    }


def main():
    try:
        plan = plan_trip()
    except ValidationError as error:
        raise ActivityError("Invalid trip suggestion. Retry the planner.") from error
    print(f"\n{plan['departure_city']} to {plan['destination']}")
    flight = plan["flight_info"]
    print(f"Fictional flight: {flight['airline']} {flight['flight_number']} "
          f"{flight['departure_time']} to {flight['arrival_time']}")
    for day, activities in enumerate(plan["itinerary"]["daily_activities"], 1):
        print(f"Day {day}: " + " / ".join(activities))
    return "trip_plan.json", plan


if __name__ == "__main__":
    run(__file__, main)
