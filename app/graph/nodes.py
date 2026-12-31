from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from app.config import llm
from app.graph.state import TripState
# from app.tools.flight_tool import search_flights
# from app.tools.tavily_tool import tavily_search
from mcp_code.mcp_client import tavily_mcp_search,aviation_mcp_call 
import asyncio
from app.config import llm
# def flight_agent(state: TripState):
#     query = state["user_query"]
#     flight_data = aviation_mcp_call(query)
#     return {
#         "flight_results": flight_data,
#         "messages": [
#             AIMessage(content="Flight results fetched")
#         ],
#         "llm_calls": state.get("llm_calls", 0) + 1,
#     }

def flight_agent(state: TripState):
    prompt = """"
    You are a travel flight expert. 
    User query: {query}
    Airport Information: {airport_data}
    Airline Information: {airline_data}
    Generate:
    1. Likely departure airport
    2. Likely arrival airport
    3. Airlines serving this route
    4. Typical flight duration
    5. Estimated airfare range
    6. Peak season pricing warning
    7. Booking service

    Return concise travel guidance.
    """
    query = state['user_query']
    try:
        airports  = asyncio.run(aviation_mcp_call("list_airports"))
        airlines = asyncio.run(aviation_mcp_call("list_airlines"))
        final_prompt = prompt.format(
            query = query,
            airport_data = str(airports)[:3000],
            airline_data = str(airlines)[:3000]
        )
        response = llm.invoke(
            [
                SystemMessage(content="You are an expert flight planner."),
                HumanMessage(content= final_prompt)
            ]
        )
        flight_data = response.content
    except Exception as e:
        flight_data= f"Flight Information unavailable: {str(e)}"
    return {
        "flight_results": flight_data,
        "llm_calls": state.get('llm_calls',0)+1,
        "messages":[
        AIMessage(content="Flight recommendation generated.")
        ]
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
