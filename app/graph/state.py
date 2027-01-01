import operator
from typing import Annotated, TypedDict
from langchain_core.messages import AnyMessage


class TripState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    user_query: str
    flight_results: str
    hotel_results: str
    weather_results:str
    itinerary: str
    llm_calls: int
