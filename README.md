# Agentic Incident Response System

A portfolio-ready local demo of an incident-response workflow orchestrated with **LangGraph** and exposed through **FastAPI**.

The demo accepts a sample production incident, runs focused analysis steps, proposes a response, and pauses for human approval before any simulated remediation is marked complete.

> **Scope and honesty:** This is a self-contained demonstration. Analysis agents use transparent, deterministic rules so it runs without API keys or access to real infrastructure. It does not connect to production systems, execute shell commands, or remediate real incidents. Google ADK integration and real monitoring/ticketing connectors are future extensions.

## Features

- Multi-step workflow: triage → diagnosis → response planning → human approval.
- LangGraph state graph for explicit workflow orchestration.
- FastAPI endpoints for submitting incidents and reviewing approval requests.
- Human-in-the-loop approval gate for high-severity incidents.
- Sample incidents and unit tests.
- Structured JSON responses suitable for a future React/Next.js dashboard.

## Architecture

```mermaid
flowchart TD
    A[Incident submitted] --> B[Triage agent]
    B --> C[Diagnosis agent]
    C --> D[Response planner]
    D --> E{Human approval required?}
    E -->|Yes| F[Await human decision]
    E -->|No| G[Plan ready]
    F --> H{Approved?}
    H -->|Yes| G
    H -->|No| I[Escalated / not approved]
```

## Tech stack

- Python 3.11+
- LangGraph
- FastAPI
- Pydantic
- Pytest

## Run locally

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the interactive API docs at http://127.0.0.1:8000/docs.

## Try it

Submit an incident:

```bash
curl -X POST "http://127.0.0.1:8000/incidents" -H "Content-Type: application/json" -d "{\"title\":\"Checkout API elevated error rate\",\"description\":\"Customers report intermittent checkout failures. HTTP 5xx rate is 18%.\",\"service\":\"checkout-api\",\"severity\":\"high\"}"
```

List incidents:

```bash
curl http://127.0.0.1:8000/incidents
```

Approve a proposed plan:

```bash
curl -X POST "http://127.0.0.1:8000/incidents/INCIDENT_ID/approval" -H "Content-Type: application/json" -d "{\"approved\":true,\"reviewer\":\"portfolio-reviewer\"}"
```

Reject by setting `"approved": false`.

## Demo diagnostic signals

- `5xx`, `timeout`, `latency` → availability/performance signal.
- `memory`, `oom` → memory pressure signal.
- `database`, `connection pool`, `deadlock` → database signal.
- `deploy`, `release`, `version` → recent deployment signal.

These are simple demo rules, not production-grade diagnosis.

## Run tests

```bash
pytest -q
```

## Project structure

```text
agentic-incident-response/
├── app/
│   ├── __init__.py
│   ├── agents.py
│   ├── graph.py
│   ├── main.py
│   ├── schemas.py
│   └── store.py
├── tests/
│   └── test_workflow.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Roadmap

- [ ] Add Google ADK agent adapters for specialized investigation tasks.
- [ ] Add an LLM-backed diagnosis option with explicit model configuration.
- [ ] Add observability for agent latency, token usage, and evaluation results.
- [ ] Add authenticated monitoring and ticketing integrations.
- [ ] Build a React/Next.js dashboard.
- [ ] Add PostgreSQL persistence.

## Safety

This project is for demonstration and learning. It does not access production infrastructure or perform real remediation. Keep human approval and least-privilege controls in place when building real incident-response automation.

## Author

**Divya Reddy**  
[GitHub](https://github.com/Divya-reddy-Ai) · [LinkedIn](https://www.linkedin.com/in/divyareddy04/)
