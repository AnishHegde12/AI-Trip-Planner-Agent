from pathlib import Path
import traceback
import uvicorn
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.graph.workflow import run_trip_agent
import nest_asyncio
nest_asyncio.apply()


BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="TripNova AI",
    description="Langgraph Multi-Agent Trip planner with FastAPI Frontend"
)
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR/"static")),
    name='static'
)
template= Jinja2Templates(
    directory= str(BASE_DIR/"templates")
)

class TripRequest(BaseModel):
    message:str
    thread_id: str|None=None

@app.get('/', response_class=HTMLResponse)
async def home(request: Request):
    return template.TemplateResponse(
        request=request,
        name= "index.html",
        context={}
    )

@app.post("/api/travel")
async def trip_planner(request_data: TripRequest):
    try:
        user_message = request_data.message.strip()
        if not user_message:
            return JSONResponse(
                status_code=400,
                content={
                    "success":False,
                    "error":"Message cannot be empty."
                }
            )
        result = run_trip_agent(
            user_input=user_message,
            thread_id=request_data.thread_id
        )
        return JSONResponse(
            content={
                "success":True,
                "thread_id": result['thread_id'],
                "answer": result['answer'],
                "flight_results": result['flight_results'],
                "hotel_results": result['hotel_results'],
                "itinerary":result['itinerary'],
                "llm_calls": result['llm_calls']
            }
        )
    except Exception as e:
        print("ERROR:", e)
        traceback.print_exc()

        return JSONResponse(
            status_code= 500,
            content={
                "success":False,
                "error": str(e)
            }
        )

@app.get("/health")
async def health_check():
    return {
        "status":"ok",
        "message": "AI Trip Planner API is running"
    }

@app.get("/favicon.ico")
async def favicon():
    return JSONResponse(content={})

if __name__=="__main__":
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )