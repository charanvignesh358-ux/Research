"""
🌐 ENHANCED MAIN API - FastAPI with WebSocket Streaming
Production-ready API with real-time research streaming capability
"""

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from backend.app.graph import graph
from backend.app.chat import router as chat_router
import asyncio
import json
from typing import Dict, Any

load_dotenv()

app = FastAPI(
    title="Autonomous Research Agent API",
    description="Production-ready AI research agent with RAG and multi-agent orchestration",
    version="2.0.0"
)

# Include chat router
app.include_router(chat_router)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResearchRequest(BaseModel):
    """Request model for research tasks"""
    task: str
    depth: str = "standard"  # standard, deep, comprehensive


class ResearchResponse(BaseModel):
    """Response model for completed research"""
    project_scope: Dict[str, Any]
    literature_review: list
    retrieved_chunks: list
    architecture_design: str
    statistics: list
    images: list
    evaluation_metrics: Dict[str, Any]
    final_paper: str
    logs: list


# ========== REST API ENDPOINT ==========

@app.post("/research", response_model=ResearchResponse)
async def run_research(request: ResearchRequest):
    """
    Execute autonomous research pipeline
    
    - **task**: Research topic or question
    - **depth**: Research depth (standard/deep/comprehensive)
    """
    try:
        initial_state = {
            "task": request.task,
            "logs": [],
            "current_phase": "Planning",
            "project_scope": {},
            "literature_review": [],
            "retrieved_chunks": [],
            "architecture_design": "",
            "statistics": [],
            "images": [],
            "evaluation_metrics": {},
            "final_paper": "",
            "messages": []
        }
        
        # Execute the research graph
        result = await graph.ainvoke(initial_state)
        
        # Return structured response
        return {
            "project_scope": result.get("project_scope", {}),
            "literature_review": result.get("literature_review", []),
            "retrieved_chunks": result.get("retrieved_chunks", []),
            "architecture_design": result.get("architecture_design", ""),
            "statistics": result.get("statistics", []),
            "images": result.get("images", []),
            "evaluation_metrics": result.get("evaluation_metrics", {}),
            "final_paper": result.get("final_paper", ""),
            "logs": result.get("logs", [])
        }
        
    except Exception as e:
        print(f"Error in research pipeline: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ========== WEBSOCKET ENDPOINT FOR STREAMING ==========

class ConnectionManager:
    """Manages WebSocket connections"""
    
    def __init__(self):
        self.active_connections: list[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def send_update(self, websocket: WebSocket, data: dict):
        await websocket.send_json(data)


manager = ConnectionManager()


@app.websocket("/ws/research")
async def research_websocket(websocket: WebSocket):
    """
    WebSocket endpoint for real-time research streaming
    
    Sends updates as each agent completes its work:
    - Planning phase
    - Search phase
    - Reading phase
    - Analysis phase
    - Verification phase
    - Report generation phase
    """
    await manager.connect(websocket)
    
    try:
        while True:
            # Receive task from client
            data = await websocket.receive_json()
            task = data.get("task", "")
            
            if not task:
                await websocket.send_json({
                    "type": "error",
                    "message": "No task provided"
                })
                continue
            
            # Send start notification
            await websocket.send_json({
                "type": "status",
                "phase": "started",
                "message": "Research pipeline initiated"
            })
            
            # Initialize state
            initial_state = {
                "task": task,
                "logs": [],
                "current_phase": "Planning",
                "project_scope": {},
                "literature_review": [],
                "retrieved_chunks": [],
                "architecture_design": "",
                "statistics": [],
                "images": [],
                "evaluation_metrics": {},
                "final_paper": "",
                "messages": []
            }
            
            try:
                # Stream through the graph
                async for event in graph.astream(initial_state):
                    # Extract node name and state
                    for node_name, node_state in event.items():
                        current_phase = node_state.get("current_phase", node_name)
                        logs = node_state.get("logs", [])
                        
                        # Send phase update
                        await websocket.send_json({
                            "type": "phase_update",
                            "phase": current_phase,
                            "node": node_name,
                            "logs": logs[-3:] if logs else [],  # Last 3 logs
                            "data": {
                                "project_scope": node_state.get("project_scope"),
                                "literature_review": node_state.get("literature_review"),
                                "retrieved_chunks": node_state.get("retrieved_chunks"),
                                "architecture_design": node_state.get("architecture_design"),
                                "statistics": node_state.get("statistics"),
                                "images": node_state.get("images"),
                                "evaluation_metrics": node_state.get("evaluation_metrics"),
                                "final_paper": node_state.get("final_paper")
                            }
                        })
                        
                        # Small delay for smooth streaming
                        await asyncio.sleep(0.1)
                
                # Send completion
                await websocket.send_json({
                    "type": "complete",
                    "message": "Research pipeline completed successfully"
                })
                
            except Exception as e:
                await websocket.send_json({
                    "type": "error",
                    "message": f"Error in research pipeline: {str(e)}"
                })
    
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected")
    except Exception as e:
        print(f"WebSocket error: {e}")
        manager.disconnect(websocket)


# ========== HEALTH CHECK ==========

@app.get("/")
async def root():
    """API health check"""
    return {
        "status": "online",
        "service": "Autonomous Research Agent API",
        "version": "2.0.0",
        "endpoints": {
            "research": "/research",
            "websocket": "/ws/research",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "agents": ["planner", "searcher", "reader", "analyst", "fact_checker", "reporter"],
        "features": ["RAG", "WebSocket Streaming", "Multi-Agent Orchestration"]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
