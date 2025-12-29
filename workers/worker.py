import time
import random

def run_task(task):
    print(f"Worker: executing {task['name']}")
    time.sleep(task.get("duration", 1))  # simula trabajo
    
    failure = random.random()
    if failure < 0.9:
        return "success"
    else:
        return "failed"