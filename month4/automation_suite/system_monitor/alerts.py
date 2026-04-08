from utils.logger import logger
from datetime import datetime

class AlertSystem:
    def __init__(self, email_sender=None, alert_receiver=None):
        self.email_sender = email_sender
        self.alert_receiver = alert_receiver
        self.last_alerts = {}

    def process_alerts(self, alerts):
        """Log alerts and send emails if configured"""
        for alert in alerts:
            # Prevent spamming the same alert too frequently
            if alert in self.last_alerts:
                time_diff = datetime.now() - self.last_alerts[alert]
                if time_diff.total_seconds() < 300: # 5 minute cooldown
                    continue

            logger.warning(f"SYSTEM ALERT: {alert}")
            self.last_alerts[alert] = datetime.now()

            # If email sender is available, send alert email
            if self.email_sender and self.alert_receiver:
                self._send_alert_email(alert)

    def _send_alert_email(self, alert):
        subject = f"🚨 Critical System Alert: {alert.split(':')[0]}"
        context = {
            "title": "System Performance Alert",
            "name": "Administrator",
            "message": f"Critical threshold exceeded on your system:",
            "items": [alert, f"Detected at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"]
        }
        self.email_sender.send_templated_email(
            self.alert_receiver,
            subject,
            "base_email.html",
            context
        )
