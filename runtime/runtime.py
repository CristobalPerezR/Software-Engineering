import json
import os
from datetime import datetime, timezone
from pathlib import Path

today = datetime.now(timezone.utc).isoformat(timespec="seconds").split("+")[0]
today_formated = str(today).replace(":","-")

RUNTIME_FILE = f"runtime/results/run_{today_formated}.json"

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
    
def get_today():
    return today_formated