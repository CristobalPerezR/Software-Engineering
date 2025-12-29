import time
from runtime.runtime import get_today
import json
import os

_metrics = {
    "tasks_total": 0,
    "tasks_success": 0,
    "tasks_failed": 0,
    "tasks_skipped": 0,
}

def record_start():
    return time.time()

def record_success():
    _metrics["tasks_total"] += 1
    _metrics["tasks_success"] += 1

def record_failure():
    _metrics["tasks_total"] += 1
    _metrics["tasks_failed"] += 1

def record_skipped():
    _metrics["tasks_total"] += 1
    _metrics["tasks_skipped"] += 1

def get_metrics():
    return dict(_metrics)

def save_metrics():
    today = get_today()
    METRIC_FILE = "runtime/metrics/metrics.json"
    if os.path.exists(METRIC_FILE):
        with open(METRIC_FILE) as f:
            data = json.load(f)
    else:
        data = {}
    
    data[today] = _metrics
    with open(METRIC_FILE, "w") as f:
        json.dump(data, f, indent=2)