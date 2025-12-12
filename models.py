from pydantic import BaseModel
from typing import Dict, Any

class CreateGraphRequest(BaseModel):
    nodes: Dict[str, Dict[str, Any]]
    start: str
    end: str = "end"

class RunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any] = {}