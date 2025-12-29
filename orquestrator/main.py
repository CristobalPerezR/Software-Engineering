import yaml
import time
from workers.worker import run_task
from runtime.runtime import save_result, load_results

results = load_results()

with open("./config/tasks.yaml") as f:
    tasks_list = yaml.safe_load(f)["tasks"]

tasks = {task["name"]: task for task in tasks_list}

def can_execute(task_name):
    task = tasks[task_name]

    if "fallback_for" in task:
        ref = task["fallback_for"]
        return results.get(ref) == "failed"
    
    if "depends_on" in task:
        return all(results.get(dep) == "success" for dep in task["depends_on"])
    
    if "depends_on_any" in task:
        return any(results.get(dep) == "success" for dep in task["depends_on_any"])
    
    return True

def execute_task(task_name):
    task = tasks[task_name]
    max_retries = task.get("retries", 0)
    attempt = 0

    while attempt <= max_retries:
        try:
            print(f"Orchestrator: executing {task_name}, attempt {attempt+1}")
            result = run_task(task)
            results[task_name] = result
            save_result(task_name, result)
            return
        except Exception as e:
            print(f"Task {task_name} failed: {e}")
            attempt += 1
            results[task_name] = "failed"
            save_result(task_name, "failed")
    print(f"Task {task_name} marked as failed after {max_retries+1} attempts")


remaining = set(tasks.keys())
ordered_tasks = [task["name"] for task in tasks_list]

while remaining:
    progress = False
    for task_name in ordered_tasks:
        if task_name in remaining and can_execute(task_name):
            execute_task(task_name)
            remaining.remove(task_name)
            progress = True
    if not progress:
        print("No more executable tasks. Remaining:", remaining)
        break

print("Batch execution finished")