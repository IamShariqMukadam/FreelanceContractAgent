from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from typing import TypedDict, Optional
import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from agents.review_agent import review_contract
from agents.negotiation_agent import generate_counterproposal
from agents.scope_monitor_agent import check_scope_drift
from agents.dispute_agent import compile_dispute

class AgentState(TypedDict):
    pdf_path: str
    review_results: Optional[list]
    negotiation_done: bool
    scope_check: Optional[dict]
    dispute_needed: bool
    dispute_report: Optional[str]
    human_approved: Optional[bool]

def review_node(state):
    state["review_results"] = review_contract(state["pdf_path"])
    return state

def negotiation_node(state):
    for r in state["review_results"]:
        if r["risk"]["risk_level"] == "High":
            r["counterproposal"] = generate_counterproposal(r["clause"], r["risk"]["matched_risk_type"])
    state["negotiation_done"] = True
    return state

def human_review_node(state):
    # Interrupt point — pauses graph, waits for external approval before continuing
    return state

def route_after_human(state):
    return "dispute" if state.get("dispute_needed") else END

def dispute_node(state):
    state["dispute_report"] = compile_dispute(state["pdf_path"], [], [], [])
    return state

graph = StateGraph(AgentState)
graph.add_node("review", review_node)
graph.add_node("negotiation", negotiation_node)
graph.add_node("human_review", human_review_node)
graph.add_node("dispute", dispute_node)

graph.set_entry_point("review")
graph.add_edge("review", "negotiation")
graph.add_edge("negotiation", "human_review")
graph.add_conditional_edges("human_review", route_after_human, {"dispute": "dispute", END: END})
graph.add_edge("dispute", END)


from langgraph.checkpoint.sqlite import SqliteSaver

with SqliteSaver.from_conn_string("data/agent_checkpoints.db") as checkpointer:
    app = graph.compile(checkpointer=checkpointer, interrupt_before=["dispute"])
    config = {"configurable": {"thread_id": "demo1"}}
    result = app.invoke({"pdf_path": "data/sample_contract.pdf", "dispute_needed": True}, config)
    print("Paused before dispute. Keys:", list(result.keys()))
    result2 = app.invoke(None, config)
    print("Final keys:", list(result2.keys()))