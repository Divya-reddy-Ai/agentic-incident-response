from uuid import uuid4
from fastapi import FastAPI, HTTPException

from app.graph import analyze_incident
from app.schemas import ApprovalRequest, IncidentCreate, IncidentRecord
from app import store

app = FastAPI(
    title="Agentic Incident Response Demo",
    description="A safe, local demonstration of a LangGraph incident workflow with human approval.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Agentic Incident Response Demo API",
        "docs": "/docs",
        "note": "Demo only: no production systems are accessed or remediated.",
    }


@app.post("/incidents", response_model=IncidentRecord, status_code=201)
def create_incident(payload: IncidentCreate):
    incident_id = f"INC-{uuid4().hex[:8].upper()}"
    result = analyze_incident({
        "incident_id": incident_id,
        "title": payload.title,
        "description": payload.description,
        "service": payload.service,
        "severity": payload.severity,
        "approval_decision": None,
    })
    record = IncidentRecord(
        incident_id=incident_id,
        title=payload.title,
        description=payload.description,
        service=payload.service,
        severity=payload.severity,
        status=result["status"],
        findings=result.get("findings", []),
        response_plan=result.get("response_plan", []),
        approval_required=result.get("approval_required", False),
    )
    return store.save(record)


@app.get("/incidents", response_model=list[IncidentRecord])
def list_incidents():
    return store.all_records()


@app.get("/incidents/{incident_id}", response_model=IncidentRecord)
def get_incident(incident_id: str):
    record = store.get(incident_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return record


@app.post("/incidents/{incident_id}/approval", response_model=IncidentRecord)
def decide_approval(incident_id: str, decision: ApprovalRequest):
    record = store.get(incident_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    if not record.approval_required:
        raise HTTPException(status_code=400, detail="This incident does not require approval")
    if record.status != "awaiting_approval":
        raise HTTPException(status_code=409, detail="This incident is no longer awaiting approval")
    updated = record.model_copy(update={
        "status": "plan_ready" if decision.approved else "escalated_not_approved",
        "reviewer": decision.reviewer,
        "approval_decision": decision.approved,
    })
    return store.update(incident_id, updated)
