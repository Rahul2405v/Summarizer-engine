# Graph Execution Engine

Simple FastAPI service to create in-memory graphs and execute them with registered task/condition nodes. Includes a small text summarization flow using `sumy`.

## Setup
- Python 3.11+
- Install deps: `pip install -r requirements.txt`
- Run server (dev): `uvicorn app:app --reload`

## API
- POST /graph/create — create and store a graph definition.
- POST /graph/run — execute a stored graph with an initial state.
- GET /graph/state/{run_id} — fetch final state for a completed run.

## Built-in tools
- split_text
- generate_summaries
- merge_summaries
- refine_summary
- length_check

## Example graph
```json
{
  "nodes": {
    "split":     {"type": "task", "function": "split_text", "next": "summaries"},
    "summaries": {"type": "task", "function": "generate_summaries", "next": "merge"},
    "merge":     {"type": "task", "function": "merge_summaries", "next": "refine"},
    "refine":    {"type": "task", "function": "refine_summary", "next": "check"},
    "check":     {
      "type": "condition",
      "condition": "state['_ok'] == True",
      "true_next": "end",
      "false_next": "split"
    }
  },
  "start": "split",
  "end": "end"
}
```

Example run payload: (POST)
```json
{
  "graph_id": "bbb6bf87-f611-4cb7-8b0b-9901f55e78e0",
  "initial_state": {
    "text": "Text fot summary",
    "chunk_size": 200,
    "max_length": 150
  }
}
```

Sample /graph/run response:
```json
{
  "run_id": "46cf1421-74e5-4c19-83dd-23dc3135f3cd",
  "final_state": {
    "text": "The FIN (Finish) flag in TCP is a control signal used to indicate the graceful ......",
    "chunk_size": 200,
    "max_length": 150,
    "_ok": false,
    "chunks": [
      "The FIN (Finish) flag in TCP is a control signal used to indicate the graceful termination of a connection. Unlike abrupt termination using the RST flag, ...."
    ],
    "log": [
      "split_text → 9 chunks",
      "generate_summaries (SUMY)",
      "merge_summaries",
      "refine_summary",
      "condition → False",
      "split_text → 9 chunks",
      "generate_summaries (SUMY)",
      "merge_summaries",
      "refine_summary",
      "condition → False",
      "max_steps (10) reached; stopping"
    ],
    "summaries": [
      "Unlike abrupt termination using the RST flag, a FIN-based closure ensures that all previousl",
      ....
    ],
    "summary": "Unlike abrupt termination using the RST flag, a FIN-based closure .....",
    "_max_steps_exceeded": true
  },
  "log": [
    "split_text → 9 chunks",
    "generate_summaries (SUMY)",
    "merge_summaries",
    "refine_summary",
    "condition → False",
    "split_text → 9 chunks",
    "generate_summaries (SUMY)",
    "merge_summaries",
    "refine_summary",
    "condition → False",
    "max_steps (10) reached; stopping"
  ]
}
```

Example state lookup (GET):
- http://localhost:8000/graph/state/<run_id>
