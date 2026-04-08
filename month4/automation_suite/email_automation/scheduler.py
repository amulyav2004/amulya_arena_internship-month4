import schedule
import time
import threading
from utils.logger import logger

class EmailScheduler:
    def __init__(self, sender):
        self.sender = sender
        self.jobs = []
        self._stop_event = threading.Event()
        self._thread = None

    def add_daily_report(self, receiver_email, report_time, report_func):
        """Schedule a daily report email"""
        def job():
            logger.info(f"Running scheduled report for {receiver_email}")
            subject, context = report_func()
            self.sender.send_templated_email(
                receiver_email, 
                subject, 
                "base_email.html", 
                context
            )

        job_instance = schedule.every().day.at(report_time).do(job)
        self.jobs.append(job_instance)
        logger.info(f"Scheduled daily report for {receiver_email} at {report_time}")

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
            logger.info("Email scheduler started in background.")

    def stop(self):
        """Stop the scheduler background thread"""
        self._stop_event.set()
        if self._thread:
            self._thread.join()
        logger.info("Email scheduler stopped.")
