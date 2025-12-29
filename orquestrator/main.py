import yaml
import time
from workers.worker import run_task
from runtime.runtime import save_result, load_results, get_today
from observability.logger import log_task_start, log_task_success, log_task_failure
from observability.metrics import record_start, record_success, record_failure, save_metrics, record_skipped
from observability.events import create_event
from runtime.event_store import append_event

'''
States: success, failed, skipped
'''

results = load_results()
EVENT_FILE = f"runtime/events/event_{get_today()}.json"

with open("./config/tasks.yaml") as f:
    tasks_list = yaml.safe_load(f)["tasks"]

tasks = {task["name"]: task for task in tasks_list}

def can_execute(task_name):
    task = tasks[task_name]

    if "fallback_for" in task:
        ref = task["fallback_for"]
        return results.get(ref) == "failed" or results.get(ref) == "skipped"
    
    if "depends_on" in task:
        return all(results.get(dep) == "success" for dep in task["depends_on"])
    
    if "depends_on_any" in task:
        return any(results.get(dep) == "success" for dep in task["depends_on_any"])
    
    return True

def skip(task_name):
    task = tasks[task_name]
    failed_deps = []

    if "depends_on" in task:
        for dep in task["depends_on"]:
            if results.get(dep) in ("failed", "skipped"):
                failed_deps.append(dep)

        return bool(failed_deps), failed_deps

    if "depends_on_any" in task:
        all_failed = True
        for dep in task["depends_on_any"]:
            if results.get(dep) not in ("failed", "skipped"):
                all_failed = False
            else:
                failed_deps.append(dep)

        return all_failed, failed_deps if all_failed else []

    if "fallback_for" in task:
        ref = task["fallback_for"]
        if results.get(ref) == "success":
            return True, [ref]

    return False, []

def execute_task(task_name):
    task = tasks[task_name]
    max_retries = task.get("retries", 0)
    attempt = 0

    while attempt <= max_retries:
        try:
            log_task_start(task_name)
            start = record_start()

            result = run_task(task)

            duration = time.time() - start

            log_task_success(task_name, duration)
            record_success()

            append_event(
                create_event(
                    event_type="TaskCompleted",
                    task=task_name,
                    metadata={}
                ), EVENT_FILE
            )

            results[task_name] = result
            save_result(task_name, result)
            return
        
        except Exception as e:
            append_event(
                create_event(
                    event_type="TaskFailed",
                    task=task_name,
                    metadata={"error": str(e)}
                ), EVENT_FILE
            )
            log_task_failure(task_name, str(e))
            record_failure()
            attempt += 1
            results[task_name] = "failed"
            save_result(task_name, "failed")
            return


remaining = set(tasks.keys())
ordered_tasks = [task["name"] for task in tasks_list]

append_event(
    create_event(
        event_type="Starting Batch System Process",
        task="SYSTEM",
        metadata={}
    ), EVENT_FILE
)

while remaining:
    progress = False
    for task_name in ordered_tasks:
        if task_name not in remaining:
            continue

        should_skip, causes = skip(task_name)

        if can_execute(task_name):
            append_event(
                create_event(
                    event_type="TaskStarted",
                    task=task_name,
                    metadata={}
                ), EVENT_FILE
            )
            execute_task(task_name)
            remaining.remove(task_name)
            progress = True


        elif should_skip:
            append_event(
                create_event(
                    event_type="TaskSkipped",
                    task=task_name,
                    metadata={"causes": causes}
                ), EVENT_FILE
            )
            record_skipped()
            results[task_name] = "skipped"
            save_result(task_name, "skipped")
            remaining.remove(task_name)
            progress = True

    if not progress:
        print("No more executable tasks. Remaining:", remaining)
        break

save_metrics()
append_event(
    create_event(
        event_type="Finished Batch System Process",
        task="SYSTEM",
        metadata={}
    ), EVENT_FILE
)
print("Batch execution finished")