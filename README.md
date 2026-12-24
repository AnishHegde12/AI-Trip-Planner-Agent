# ✈️ TripNova AI — Multi-Agent Trip Planner with MCP

TripNova AI is an open-source, AI-powered trip planning application that transforms natural-language travel requests into personalized and structured trip plans.

Built using Cohere, LangGraph, LangChain, FastAPI, and Model Context Protocol (MCP), the application leverages multiple specialized AI agents to research flights, discover hotels, retrieve weather information, and generate day-by-day travel itineraries.

Instead of switching between multiple travel websites and tools, users can simply describe their trip requirements in natural language and let TripNova AI handle the planning process.

# 🌟 Why TripNova AI?

Planning a trip involves researching flights, comparing accommodation options, checking weather conditions, and organizing daily activities. Managing all these tasks separately can be time-consuming.

TripNova AI brings everything together in one intelligent platform.

It uses a multi-agent architecture where each AI agent is responsible for a specific travel-related task. These agents collaborate through a coordinated LangGraph workflow to generate a comprehensive and practical trip plan.

# ✨ Key Features
- ✈️ Flight Research: Retrieve flight information and suggestions using OAG Data.
- 🏨 Hotel Discovery: Find accommodation options through Tavily-powered web research.
- 🌤️ Weather Updates: Retrieve destination weather information using a custom MCP server.
- 🧠 Multi-Agent Architecture: Coordinate specialized AI agents using LangGraph.
- 🔌 MCP Integration: Connect AI agents with external tools and services through Model Context Protocol.
- 🗓️ Smart Itinerary Generation: Generate structured, day-by-day trip plans based on user preferences.
- 💬 Natural Language Interaction: Describe trip requirements conversationally.
- 🌐 Web Interface: Interact with the application through a simple and intuitive frontend.
- 💾 Conversation Persistence: Store conversation state using PostgreSQL.
# 🛠️ Tech Stack
Technology	Purpose
Python 3.10+	Core programming language
FastAPI	Backend API framework
Jinja2	HTML templating
HTML, CSS, JavaScript	Frontend development
LangGraph	Multi-agent workflow orchestration
LangChain	LLM and tool integration
Cohere	Large Language Model (LLM)
Model Context Protocol (MCP)	External tool integration
PostgreSQL	Conversation state persistence
Tavily	Web search and hotel research
OAG Data	Flight information
OpenWeather	Weather information
🤖 Multi-Agent Architecture

TripNova AI follows a multi-agent workflow in which each specialized agent handles a particular aspect of trip planning.

Specialized AI Agents
1. Flight Research Agent
Retrieves flight-related information using OAG Data.
Provides flight suggestions based on the travel request.
2. Hotel Research Agent
Uses Tavily search to discover accommodation options.
Collects relevant hotel information for the destination.
3. Weather Agent
Retrieves destination weather information.
Uses a custom MCP server connected to OpenWeather.
4. Itinerary Planning Agent
Combines the collected travel information.
Generates a structured day-by-day itinerary.
5. Final Response Agent
Organizes the results from the different agents.
Produces a clear and comprehensive trip plan for the user.
Workflow Overview

The overall workflow follows this sequence:

text
                 User Request
                      |
                      v
              LangGraph Workflow
                      |
           +----------+----------+
           |          |          |
           v          v          v
         Flight     Hotel      Weather
         Agent      Agent       Agent
           |          |          |
           v          v          v
        OAG Data    Tavily   Custom Weather
           |          |          |
           +----------+----------+
                      |
                      v
               Itinerary Agent
                      |
                      v
             Final Response Agent
                      |
                      v
               Complete Trip Plan

🔌 MCP Integration

TripNova AI uses the Model Context Protocol (MCP) to connect its AI agents with external tools and services.

The project integrates MCP through the following services:

1. Tavily MCP Server
Uses the remote Tavily MCP endpoint.
Endpoint: https://mcp.tavily.com/mcp/
Supports web search for hotel research and destination information.
2. OAG Data Integration
Uses OAG Data to retrieve flight-related information.
Integrates OAG aviation data into the flight research workflow.
Provides access to relevant flight information through available OAG API services.

Developer Documentation: https://developers.oag.com/

3. Custom Weather MCP Server
Implemented using custom_weather_mcp_server.py.
Connects to OpenWeather services.
Provides weather and forecast information for travel destinations.
MCP Client

The MCP client is implemented in mcp_client.py, which provides asynchronous helper functions for interacting with the available MCP tools:

tavily_mcp_search
aviation_mcp_call
weather_mcp_search
forecast_mcp_search
extract_destination

These helper functions are used by the corresponding agents in backend.py to retrieve information from external services.

📂 Project Structure
text
TripNova-AI/
│
├── app.py                         # FastAPI application entry point
├── backend.py                     # LangGraph multi-agent workflow
├── mcp_client.py                  # MCP client and tool integrations
├── custom_weather_mcp_server.py   # Custom weather MCP server
│
├── requirements.txt               # Python dependencies
│
├── static/                        # Frontend static assets
│
├── templates/                     # Jinja2 HTML templates
│
├── tools/                         # Flight and web search integrations
│
└── README.md                      # Project documentation

⚙️ Getting Started

Follow these steps to set up and run TripNova AI locally.

Prerequisites

Make sure you have the following installed:

Python 3.10 or newer
PostgreSQL
uvx if required by your configured local MCP servers

You will also need API credentials for:

Cohere
Tavily
OAG Data
OpenWeather
1. Clone the Repository
bash
git clone <your-repository-url>
cd TripNova-AI

2. Create a Virtual Environment
bash
python -m venv .venv


Activate the environment:

Linux / macOS

bash
source .venv/bin/activate


Windows

bash
.venv\Scripts\activate

3. Install Dependencies
bash
pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root directory and add the following configuration:

env
DATABASE_URL=postgresql://user:password@localhost:5432/trip_db

COHERE_API_KEY=your_cohere_api_key

OAG_API_KEY=your_oag_api_key

TAVILY_API_KEY=your_tavily_api_key

OPENWEATHER_API_KEY=your_openweather_api_key

DEFAULT_ORIGIN_IATA=DEL


Note:

Replace the placeholder values with your actual API keys and PostgreSQL connection details.
Ensure that your PostgreSQL database is running and accessible before starting the application.
Make sure the environment variable names match those referenced in your application.
For OAG API authentication, use the Subscription-Key header with your OAG API subscription key.
Never commit your .env file or expose your API keys publicly.
5. Run the Application

Start the FastAPI application:

bash
python app.py


Once the server starts, open your browser and navigate to:

text
http://127.0.0.1:8000/


You're ready to start planning trips with TripNova AI!

🚀 API Endpoints

TripNova AI exposes the following API endpoints:

Method	Endpoint	Description
GET	/health	Check application health
POST	/api/travel	Submit a trip planning request
Example API Request

You can submit a trip planning request using cURL:

bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{"message":"Plan a 3-day trip to Tokyo with a budget of $1200"}'


The application processes the request through its multi-agent workflow and returns a generated trip plan.

🔄 How It Works

The trip planning process follows these steps:

User Input: The user submits a natural-language trip request, including the destination, duration, budget, and preferences.
Workflow Initialization: LangGraph initializes and coordinates the multi-agent workflow.
Flight Research: The flight agent retrieves relevant flight information through OAG Data.
Hotel Research: The hotel agent searches for accommodation options using Tavily MCP.
Weather Research: The weather agent retrieves destination weather information through the custom weather MCP server.
Itinerary Generation: The itinerary agent uses the available research to generate a structured day-by-day travel plan.
Final Response: The final response agent combines the results and presents the completed trip plan to the user.
🤝 Contributing

Contributions are welcome! If you would like to improve TripNova AI, add new features, or fix existing issues, feel free to contribute.

To get started:

Fork this repository.
Create a new feature branch.
Make your changes.
Commit and push your changes.
Open a Pull Request.

Suggestions, bug reports, and feature requests are always appreciated.

🙌 Acknowledgments

TripNova AI is built using modern open-source AI frameworks, multi-agent orchestration technologies, and external travel APIs.

Special thanks to the developers and communities behind:

Cohere
LangChain
LangGraph
Model Context Protocol
FastAPI
Tavily
OAG Data
OAG Developer Portal
OpenWeather

<p align="center">
<strong>TripNova AI — Plan Smarter. Explore Further. Travel Better. ✈️</strong>
</p>