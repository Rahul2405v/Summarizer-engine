from registry import TOOLS

def run_engine(graph, state):
    state.setdefault("_ok", False)

    current = graph["start"]
    nodes = graph["nodes"]
    max_steps = state.get("max_steps", 10)
    steps = 0

    while steps < max_steps:
        if current == graph["end"]:
            state.setdefault("log", []).append("END")
            return state
        node = nodes[current]
        ntype = node["type"]
        if ntype == "task":
            fn = TOOLS[node["function"]]
            fn(state)
            current = node["next"]
        elif ntype == "condition":
            result = bool(eval(node["condition"], {"state": state}))
            state.setdefault("log", []).append(f"condition → {result}")
            current = node["true_next"] if result else node["false_next"]

        else:
            raise Exception("Invalid node type")

        steps += 1

    state.setdefault("log", []).append(f"max_steps ({max_steps}) reached; stopping")
    state["_max_steps_exceeded"] = True
    return state
