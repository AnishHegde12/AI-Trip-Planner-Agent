import json
import os
import asyncio
import certifi
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
os.environ['SSL_CERT_FILE']= certifi.where()
os.environ['REQUEST_CA_BUNDLE'] = certifi.where()
load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")
avaitionstack_api_key = os.getenv("AVIATIONSTACK_API_KEY")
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
                "AVIATION_STACK_API_KEY": avaitionstack_api_key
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