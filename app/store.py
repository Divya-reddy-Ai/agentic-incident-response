from threading import Lock
from app.schemas import IncidentRecord

_records: dict[str, IncidentRecord] = {}
_lock = Lock()


def save(record: IncidentRecord) -> IncidentRecord:
    with _lock:
        _records[record.incident_id] = record
    return record


def get(incident_id: str) -> IncidentRecord | None:
    with _lock:
        return _records.get(incident_id)


def all_records() -> list[IncidentRecord]:
    with _lock:
        return list(_records.values())


def update(incident_id: str, record: IncidentRecord) -> IncidentRecord:
    with _lock:
        _records[incident_id] = record
    return record
