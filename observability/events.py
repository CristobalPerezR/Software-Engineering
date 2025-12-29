from datetime import datetime, timezone

def create_event(event_type, task=None, metadata=None):
    return {
        "event_type": event_type,
        "task": task,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": metadata or {}
    }