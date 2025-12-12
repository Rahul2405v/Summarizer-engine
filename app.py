from fastapi import FastAPI, HTTPException
from models import CreateGraphRequest, RunRequest
from registry import GRAPHS, RUNS
from engine import run_engine
import nodes
import uuid

app = FastAPI(title="Graph Execution Engine")

@app.post("/graph/create")
def create_graph(req: CreateGraphRequest):
    graph_id = str(uuid.uuid4())
    GRAPHS[graph_id] = req.dict()
    return {"graph_id": graph_id}

@app.post("/graph/run")
def run_graph(req: RunRequest):
    if req.graph_id not in GRAPHS:
        raise HTTPException(404, "Graph not found")

    graph = GRAPHS[req.graph_id]
    state = req.initial_state.copy()

    final_state = run_engine(graph, state)

    run_id = str(uuid.uuid4())
    RUNS[run_id] = final_state

    return {
        "run_id": run_id,
        "final_state": final_state,
        "log": final_state.get("log", [])
    }

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    if run_id not in RUNS:
        raise HTTPException(404, "Run not found")
    return RUNS[run_id]
