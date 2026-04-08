import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader
import os
from pathlib import Path
from utils.logger import logger

class EmailSender:
    def __init__(self, config):
        self.smtp_server = config.get("email_automation.smtp_server")
        self.smtp_port = config.get("email_automation.smtp_port")
        self.sender_email = config.get("email_automation.sender_email")
        self.app_password = config.get("email_automation.app_password")
        
        # Setup Jinja2 environment
        template_dir = Path(__file__).parent.parent / 'templates'
        self.jinja_env = Environment(loader=FileSystemLoader(str(template_dir)))

    def render_template(self, template_name, context):
        """Render HTML from template"""
        try:
            template = self.jinja_env.get_template(template_name)
            return template.render(context)
        except Exception as e:
            logger.error(f"Error rendering template {template_name}: {e}")
            return None

    def send_email(self, receiver_email, subject, body, is_html=True):
        """Send an email using SMTP"""
        if not self.sender_email or not self.app_password:
            logger.warning("Email credentials not configured. Skipping send.")
            print(f"DEBUG: Would send email to {receiver_email} with subject '{subject}'")
            return False

        try:
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = receiver_email
            msg['Subject'] = subject

            if is_html:
                msg.attach(MIMEText(body, 'html'))
            else:
                msg.attach(MIMEText(body, 'plain'))

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.app_password)
                server.send_message(msg)
            
            logger.info(f"Email sent successfully to {receiver_email}")
            return True
        except Exception as e:
            logger.error(f"Failed to send email to {receiver_email}: {e}")
            return False

    def send_templated_email(self, receiver_email, subject, template_name, context):
        """Render template and send email"""
        html_content = self.render_template(template_name, context)
        if html_content:
            return self.send_email(receiver_email, subject, html_content, is_html=True)
        return False
