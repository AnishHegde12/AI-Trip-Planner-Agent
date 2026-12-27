from tools.tavily_tool import tavliy_search
from tools.flight_tool import search_flights

# res= tavliy_search("Best hotels in India.")

# print(res)

res = search_flights("Plan a 7 days Japan trip from India")
print(res)