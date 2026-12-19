
from langgraph.graph import StateGraph, END
from typing import TypedDict

class Customer SupportState(TypedDict):
    input: str
    output: str

def agent_node(state):
    return {"output": "processed"}

graph = StateGraph(Customer SupportState)
graph.add_node("agent", agent_node)
graph.set_entry_point("agent")
graph.add_edge("agent", END)

app = graph.compile()
