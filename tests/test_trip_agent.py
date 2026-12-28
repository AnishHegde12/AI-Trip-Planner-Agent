import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.tools.tavily_tool import tavliy_search
from app.tools.flight_tool import search_flights

# res= tavliy_search("Best hotels in India.")

# print(res)

res = search_flights("Plan a 7 days Japan trip from India")
print(res)