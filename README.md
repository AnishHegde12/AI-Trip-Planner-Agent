```markdown
# ✈️ TripNova AI — Multi-Agent Trip Planner with MCP

**TripNova AI** is an open-source, AI-powered trip planning application that transforms natural-language travel requests into personalized, structured trip plans.

Built with **Cohere**, **LangGraph**, **LangChain**, **FastAPI**, and the **Model Context Protocol (MCP)**, it coordinates specialized AI agents to research flights, discover hotels, fetch weather data, and generate day-by-day itineraries—eliminating the need to bounce between separate travel tools.

---

## 🌟 Why TripNova AI?

Planning a trip usually means juggling flight searches, accommodation comparisons, weather checks, and daily schedules across disconnected sites. TripNova AI brings those steps into a single LangGraph-orchestrated workflow where each agent owns a specific part of the trip plan.

## ✨ Key Features

- ✈️ **Flight Research:** Retrieve flight information and suggestions using OAG Data.
- 🏨 **Hotel Discovery:** Find accommodation options through Tavily-powered web research.
- 🌤️ **Weather Updates:** Retrieve destination weather information via a custom MCP server.
- 🧠 **Multi-Agent Architecture:** Coordinate specialized AI agents using LangGraph.
- 🔌 **MCP Integration:** Connect agents to external tools and services through the Model Context Protocol.
- 🗓️ **Smart Itinerary Generation:** Produce structured, day-by-day plans tailored to user preferences.
- 💬 **Natural Language Interaction:** Describe trip requirements conversationally.
- 🌐 **Web Interface:** Interact with the app through a lightweight frontend.
- 💾 **Conversation Persistence:** Store conversation state in PostgreSQL.

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.10+** | Core programming language |
| **FastAPI** | Backend API framework |
| **Jinja2** | HTML templating |
| **HTML, CSS, JavaScript** | Frontend development |
| **LangGraph** | Multi-agent workflow orchestration |
| **LangChain** | LLM and tool integration |
| **Cohere** | Large Language Model (LLM) |
| **Model Context Protocol (MCP)** | External tool integration |
| **PostgreSQL** | Conversation state persistence |
| **Tavily** | Web search and hotel research |
| **OAG Data** | Flight information |
| **OpenWeather** | Weather information |

## 🤖 Multi-Agent Architecture

### Specialized AI Agents

1. **Flight Research Agent** — Retrieves flight details and suggestions via OAG Data.
2. **Hotel Research Agent** — Searches for accommodations using Tavily.
3. **Weather Agent** — Fetches destination weather via a custom MCP server connected to OpenWeather.
4. **Itinerary Planning Agent** — Synthesizes collected research into a structured day-by-day itinerary.
5. **Final Response Agent** — Organizes agent outputs into a clear, comprehensive trip plan.

### Workflow Overview

```text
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

```

## 🔌 MCP Integration

TripNova AI connects agents to external services via MCP:

1. **Tavily MCP Server**
* Remote endpoint: `https://mcp.tavily.com/mcp/`
* Supports web search for hotel research and destination context.


2. **OAG Data Integration**
* Integrates OAG aviation data into the flight research workflow (see the OAG Developer Portal).


3. **Custom Weather MCP Server**
* Implemented in `custom_weather_mcp_server.py`.
* Connects to OpenWeather for current weather and forecasts.



### MCP Client

`mcp_client.py` provides async helper functions consumed by `backend.py`:

* `tavily_mcp_search`
* `aviation_mcp_call`
* `weather_mcp_search`
* `forecast_mcp_search`
* `extract_destination`

## 📂 Project Structure

```text
TripNova-AI/
├── app.py                         # FastAPI application entry point
├── backend.py                     # LangGraph multi-agent workflow
├── mcp_client.py                  # MCP client and tool integrations
├── custom_weather_mcp_server.py   # Custom weather MCP server
├── requirements.txt               # Python dependencies
├── static/                        # Frontend static assets
├── templates/                     # Jinja2 HTML templates
├── tools/                         # Flight and web search integrations
└── README.md                      # Project documentation

```

## ⚙️ Getting Started

### Prerequisites

* **Python 3.10+**
* **PostgreSQL** (running and accessible before startup)
* **`uvx`** (if required by your configured local MCP servers)
* **API Credentials:** Cohere, Tavily, OAG Data, and OpenWeather

### 1. Clone the Repository

```bash
git clone [https://github.com/AnishHegde12/AI-Trip-Planner-Agent.git](https://github.com/AnishHegde12/AI-Trip-Planner-Agent.git)
cd AI-Trip-Planner-Agent

```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv

```

* **Linux / macOS:**
```bash
source .venv/bin/activate

```


* **Windows:**
```bash
.venv\Scripts\activate

```



### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/trip_db
COHERE_API_KEY=your_cohere_api_key
OAG_API_KEY=your_oag_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
DEFAULT_ORIGIN_IATA=DEL

```

> **Notes:**
> * Replace placeholder values with your actual credentials and verify variable names match `app.py` / `backend.py`.
> * For OAG API authentication, pass your subscription key via the `Subscription-Key` header.
> * Never commit `.env` or expose API keys publicly.
> 
> 

### 5. Run the Application

```bash
python app.py

```

Open `http://127.0.0.1:8000/` in your browser.

## 🚀 API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/health` | Check application health |
| `POST` | `/api/travel` | Submit a trip planning request |

### Example Request

```bash
curl -X POST [http://127.0.0.1:8000/api/travel](http://127.0.0.1:8000/api/travel) \
  -H "Content-Type: application/json" \
  -d '{"message":"Plan a 3-day trip to Tokyo with a budget of $1200"}'

```

## 🔄 How It Works

1. **User Input:** Submit destination, duration, budget, and preferences in natural language.
2. **Workflow Initialization:** LangGraph sets up and coordinates the multi-agent graph.
3. **Flight Research:** Fetches flight options via OAG Data.
4. **Hotel Research:** Searches accommodations via Tavily MCP.
5. **Weather Research:** Pulls destination weather from the custom MCP server.
6. **Itinerary Generation:** Builds a structured day-by-day schedule.
7. **Final Response:** Aggregates results into a single trip plan.

## 🤝 Contributing

Contributions, bug reports, and feature requests are welcome:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and commit them.
4. Push your branch and open a Pull Request.

## 🙌 Acknowledgments

Thanks to the teams and communities behind **Cohere**, **LangChain**, **LangGraph**, **Model Context Protocol**, **FastAPI**, **Tavily**, **OAG Data** (OAG Developer Portal), and **OpenWeather**.
