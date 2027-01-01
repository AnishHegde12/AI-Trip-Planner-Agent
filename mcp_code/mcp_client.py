import json
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import asyncio
import certifi
from app.config import llm
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
os.environ['SSL_CERT_FILE']= certifi.where()
os.environ['REQUEST_CA_BUNDLE'] = certifi.where()
load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")
avaitionstack_api_key = os.getenv("AVIATIONSTACK_API_KEY")
weather_api_key= os.getenv("OPENWEATHER_API_KEY")
client = MultiServerMCPClient(
    {
        "tavily":{
            "transport":"streamable_http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={tavily_api_key}"
        },
        "aviationstack":{
            'transport':"stdio",
            "command":"uvx",
            "args":[
                "aviationstack-mcp"
            ],
            "env":{
                "AVIATION_STACK_API_KEY": avaitionstack_api_key or ""
            }
        },
        "weather":{
            "transport":"stdio",
            "command":sys.executable,
            "args":[
                r"C:\Users\apeks\Downloads\TripNova-AI\mcp_code\weather_mcp_server.py"
            ],
            "env":{
                'OPENWEATHER_API_KEY': weather_api_key or ""
            }
        }
    }
)

search_tool, avaition_tools= None, {}

async def initialize_mcp():
    global search_tool, avaition_tools
    if search_tool is not None and avaition_tools:
        return
    tools = await client.get_tools()
    print("Available MCP Tools:\n")
    for tool in tools:
        print(tool.name)

    search_tool = next(
        tool for tool in tools if tool.name == "tavily_search"
    )
    avaition_tools = {
        tool.name : tool
        for tool in tools if "tavily_" not in tool.name
    }


async def tavily_mcp_search(query:str):
    await initialize_mcp()
    result = await search_tool.ainvoke(
        {
            "query":query
        }
    )
    return result

async def aviation_mcp_call(tool_name: str,tool_args: dict = None):
    tools = await client.get_tools()
    tool = next(
        t for t in tools if t.name == tool_name
    )
    result = await tool.ainvoke(
        tool_args or {}
    )
    return result


weather_tool, forecast_tool = None, None

async def initialize_weather_tools():
    global weather_tool, forecast_tool

    if weather_tool is not None:
        return
    tools = await client.get_tools()

    weather_tool = next(
        t for t in tools if t.name == "get_current_weather"
    )
    forecast_tool = next(
        t for t in tools if t.name == "get_forecast"
    )

async def weather_mcp_search(city:str):
    await initialize_weather_tools()

    return await weather_tool.ainvoke(
        {
            "city":city
        }
    )
async def forecast_mcp_search(city:str):
    await initialize_weather_tools()

    return await forecast_tool.ainvoke(
        {
            "city":city
        }
    )

def extract_destination(query:str):
#     prompt = f"""
#     Extract only the main destination city name for weather lookup.
#     If the query mentions a country instead of a city (e.g. Japan, India, France), return its capital or main tourist city (e.g. Tokyo, New Delhi, Paris).
#     Query: {query}
#     Return only the city name with no punctuation or extra text.
# """
    prompt = f"""
    Extract only the destination city or country.

    Query:
    {query}

    Return only destination name.
    """

    response = llm.invoke(prompt)
    return response.content.strip().strip(".,!?;:\"'")


async def get_all_tools():
    tools = await client.get_tools()
    print("Available MCP Tools:\n")
    for tool in tools:
        print(tool.name)