import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp_code.mcp_client import get_all_tools, tavily_mcp_search

if __name__=="__main__":
    # asyncio.run(tavily_mcp_search("Who is PM of India?"))
    asyncio.run(get_all_tools())