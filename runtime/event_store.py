import os
import json

def append_event(event, event_file):
    os.makedirs(os.path.dirname(event_file), exist_ok=True)

    if os.path.exists(event_file):
        with open(event_file, "r") as f:
            events = json.load(f)
    else:
        events = []

    events.append(event)

    with open(event_file, "w") as f:
        json.dump(events, f, indent=2)