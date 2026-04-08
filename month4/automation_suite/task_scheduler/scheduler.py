import schedule
import time
import threading
from utils.logger import logger
from datetime import datetime

class TaskScheduler:
    def __init__(self):
        self.jobs = {}
        self._stop_event = threading.Event()
        self._thread = None

    def add_task(self, name, interval_seconds, task_func):
        """Add a task that runs every N seconds"""
        job = schedule.every(interval_seconds).seconds.do(task_func)
        self.jobs[name] = job
        logger.info(f"Task '{name}' scheduled every {interval_seconds} seconds.")

    def add_daily_task(self, name, time_str, task_func):
        """Add a task that runs daily at a specific time (HH:MM)"""
        job = schedule.every().day.at(time_str).do(task_func)
        self.jobs[name] = job
        logger.info(f"Task '{name}' scheduled daily at {time_str}.")

    def remove_task(self, name):
        """Remove a scheduled task by name"""
        if name in self.jobs:
            schedule.cancel_job(self.jobs[name])
            del self.jobs[name]
            logger.info(f"Task '{name}' removed.")

    def run_scheduler(self):
        """Internal loop to run pending tasks"""
        while not self._stop_event.is_set():
            schedule.run_pending()
            time.sleep(1)

    def start(self):
        """Start scheduler in a background thread"""
        if self._thread is None or not self._thread.is_alive():
            self._stop_event.clear()
            self._thread = threading.Thread(target=self.run_scheduler, daemon=True)
            self._thread.start()
            logger.info("Universal Task Scheduler started.")

    def stop(self):
        """Stop the scheduler background thread"""
        self._stop_event.set()
        if self._thread:
            self._thread.join()
        logger.info("Universal Task Scheduler stopped.")
