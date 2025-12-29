import json
import os
import datetime
from pathlib import Path

today = datetime.datetime.today()

RUNTIME_FILE = f"runtime/results {str(today).replace(":", "_").replace(".", "_")}.json"

def save_result(task_name, result):
    if os.path.exists(RUNTIME_FILE):
        with open(RUNTIME_FILE) as f:
            data = json.load(f)
    else:
        data = {}
    data[task_name] = result
    with open(RUNTIME_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_results():
    if os.path.exists(RUNTIME_FILE):
        with open(RUNTIME_FILE) as f:
            return json.load(f)
    else:
        return {}