from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from app.config import llm
from app.graph.state import TripState
from app.tools.flight_tool import search_flights
# from app.tools.tavily_tool import tavily_search
from mcp_code.mcp_client import tavily_mcp_search
import asyncio
def flight_agent(state: TripState):
    query = state["user_query"]
    flight_data = search_flights(query)
    return {
        "flight_results": flight_data,
        "messages": [
            AIMessage(content="Flight results fetched")
        ],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }


def hotel_agent(state: TripState):
    query = f"Best Hotels for {state['user_query']}"
    hotel_data = asyncio.run(tavily_mcp_search(query))
    return {
        "hotel_results": hotel_data,
        "messages": [
            AIMessage(content="Hotel information fetched")
          ],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }


def itinerary_agent(state: TripState):
    prompt = f"""
Create a complete travel itinerary.
user query: {state['user_query']}
flight results: {state['flight_results']}
hotel results: {state['hotel_results']}
Make the itinerary practical, budget aware and easy to follow.
"""
    response = llm.invoke([
        SystemMessage(content="You are an expert travel planner."),
        HumanMessage(content=prompt),
    ])
    return {
        "itinerary": response.content,
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }


def final_agent(state: TripState):
    final_prompt = f"""
Generate the final travel response for the user.
User Request: {state['user_query']}
Flights: {state['flight_results']}
Hotels: {state['hotel_results']}
Itinerary: {state['itinerary']}
Start the response with a single `# ` markdown headline tailored to the user's request, in the style of:
# <Destination> Trip Planning: A <N>-Day Adventure from <Origin>
(For example: `# Japan Trip Planning: A 7-Day Adventure from India`. Adapt naturally if days or origin are not specified.)

Then format the final answer beautifully using these sections:
1. Trip Summary
2. Flight Information
3. Hotel Suggestions
4. Day-by-Day Itinerary
5. Estimated Budget
6. Final Recommendation

Important:
- Be clear and practical
- Mention that live flight api may not provide ticket prices if pricing is unavailable
- Keep the response useful for real travel planning.
"""
    response = llm.invoke([
        SystemMessage(content="You are a professional AI travel booking assistant."),
        HumanMessage(content=final_prompt),
    ])
    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }
