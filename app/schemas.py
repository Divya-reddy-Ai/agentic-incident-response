from typing import Literal
from pydantic import BaseModel, Field

Severity = Literal["low", "medium", "high", "critical"]


class IncidentCreate(BaseModel):
    title: str = Field(min_length=4, max_length=160)
    description: str = Field(min_length=10, max_length=4000)
    service: str = Field(min_length=2, max_length=100)
    severity: Severity = "medium"


class ApprovalRequest(BaseModel):
    approved: bool
    reviewer: str = Field(min_length=2, max_length=100)


class IncidentRecord(BaseModel):
    incident_id: str
    title: str
    description: str
    service: str
    severity: Severity
    status: str
    findings: list[str]
    response_plan: list[str]
    approval_required: bool
    reviewer: str | None = None
    approval_decision: bool | None = None
