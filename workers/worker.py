import time
import random

def run_task(task):
    time.sleep(task.get("duration", 1))
    
    failure = random.random()
    if failure < 0.5:
        return "success"
    else:
        raise Exception("Sample Error")