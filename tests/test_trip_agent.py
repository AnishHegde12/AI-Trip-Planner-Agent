import asyncio
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mcp"))

from mcp_client import get_all_tools

if __name__=="__main__":
    asyncio.run(get_all_tools())