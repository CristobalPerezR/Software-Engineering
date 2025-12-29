import logging
import os
from datetime import datetime

LOG_DIR = "runtime/logs"
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename = f"{LOG_DIR}/batch.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def log_task_start(taskname):
    logging.info(f"Task tarted: {taskname}")

def log_task_success(taskname, duration):
    logging.info(f"Task success: {taskname} | duration={duration:.2f}s")

def log_task_failure(taskname, error):
    logging.error(f"Task failed: {taskname} | error={error}")

def log_task_skipped(taskname, reason):
    logging.info(f"Task skipped: {taskname} | reason={reason}")