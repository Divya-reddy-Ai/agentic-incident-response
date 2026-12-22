from typing import Any


def triage_agent(state: dict[str, Any]) -> dict[str, Any]:
    # Classify urgency and identify initial incident context.
    severity = state["severity"]
    return {
        "triage_summary": f"{severity.upper()} severity incident affecting {state['service']}.",
        "approval_required": severity in {"high", "critical"},
        "findings": [f"Initial severity: {severity}"],
    }


def diagnosis_agent(state: dict[str, Any]) -> dict[str, Any]:
    # Transparent keyword-based diagnostic hypotheses for the demo.
    text = f"{state['title']} {state['description']}".lower()
    findings: list[str] = []
    signals = [
        (("5xx", "error rate", "timeout", "latency"), "Availability or performance degradation signal detected."),
        (("memory", "oom", "out of memory"), "Memory pressure signal detected."),
        (("database", "connection pool", "deadlock"), "Database connectivity or contention signal detected."),
        (("deploy", "release", "version"), "Recent deployment or version-change signal detected."),
    ]
    for keywords, message in signals:
        if any(keyword in text for keyword in keywords):
            findings.append(message)
    if not findings:
        findings.append("No known keyword signal detected; further human investigation is recommended.")
    return {"findings": state.get("findings", []) + findings}


def response_planner_agent(state: dict[str, Any]) -> dict[str, Any]:
    plan = [
        f"Review current health metrics and logs for {state['service']}.",
        "Compare the incident start time with recent changes and deployments.",
        "Assign an on-call owner and document findings in the incident record.",
    ]
    if state.get("approval_required"):
        plan.append("Obtain an authorized human decision before any remediation.")
    else:
        plan.append("Have the service owner validate the proposed investigation steps.")
    return {"response_plan": plan}


def approval_gate(state: dict[str, Any]) -> dict[str, Any]:
    if state.get("approval_required") and state.get("approval_decision") is None:
        return {"status": "awaiting_approval"}
    if state.get("approval_decision") is False:
        return {"status": "escalated_not_approved"}
    return {"status": "plan_ready"}
