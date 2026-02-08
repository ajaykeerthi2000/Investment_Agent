from langgraph.graph import StateGraph, START, END

from app.schemas.state import AgentState
from app.nodes import (
    positive_node,
    financial_node,
    sentiment_node,
    risk_node,
)
from app.nodes.decision import decision_node


def build_graph():

    builder = StateGraph(AgentState)

    # add nodes
    builder.add_node("positive", positive_node)
    builder.add_node("financial", financial_node)
    builder.add_node("sentiment", sentiment_node)
    builder.add_node("risk", risk_node)
    builder.add_node("decision", decision_node)

    # FAN OUT
    builder.add_edge(START, "positive")
    builder.add_edge(START, "financial")
    builder.add_edge(START, "sentiment")
    builder.add_edge(START, "risk")

    # FAN IN
    builder.add_edge("positive", "decision")
    builder.add_edge("financial", "decision")
    builder.add_edge("sentiment", "decision")
    builder.add_edge("risk", "decision")

    builder.add_edge("decision", END)

    return builder.compile()
