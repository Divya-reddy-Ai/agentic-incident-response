from typing import Any, TypedDict
from langgraph.graph import END, START, StateGraph

from app.agents import triage_agent, diagnosis_agent, response_planner_agent, approval_gate


class IncidentState(TypedDict, total=False):
    incident_id: str
    title: str
    description: str
    service: str
    severity: str
    triage_summary: str
    findings: list[str]
    response_plan: list[str]
    approval_required: bool
    approval_decision: bool | None
    status: str


def build_workflow():
    graph = StateGraph(IncidentState)
    graph.add_node("triage", triage_agent)
    graph.add_node("diagnosis", diagnosis_agent)
    graph.add_node("response_planning", response_planner_agent)
    graph.add_node("approval_gate", approval_gate)
    graph.add_edge(START, "triage")
    graph.add_edge("triage", "diagnosis")
    graph.add_edge("diagnosis", "response_planning")
    graph.add_edge("response_planning", "approval_gate")
    graph.add_edge("approval_gate", END)
    return graph.compile()


workflow = build_workflow()


def analyze_incident(payload: dict[str, Any]) -> dict[str, Any]:
    return workflow.invoke(payload)
