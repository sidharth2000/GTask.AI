from langgraph.graph import StateGraph, START, END

from gtaskbot.graph.state import GTaskBotState
from gtaskbot.graph.nodes import intent_coordinator_agent


def build_graph():
    builder = StateGraph(GTaskBotState)
    # Nodes
    builder.add_node("intent_coordinator", intent_coordinator_agent)
    # Edges
    builder.add_edge(START, "intent_coordinator")
    builder.add_edge("intent_coordinator", END)
    # Graph
    return builder.compile()