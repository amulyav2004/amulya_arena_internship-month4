import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from config import config
from email_automation.sender import EmailSender
from utils.logger import logger

def test_email_system():
    # Load config and override for testing (simulated credentials)
    sender = EmailSender(config)
    
    receiver = "test-recipient@example.com"
    subject = "🚀 Automation Suite: Weekly Update"
    
    context = {
        "title": "Weekly Progress Report",
        "name": "User",
        "message": "The automation suite has successfully completed the following tasks this week:",
        "items": [
            "File Organization: 124 files processed",
            "Web Scraping: 5,000 pages indexed",
            "System Monitor: 100% uptime maintained"
        ]
    }
    
    print("Attempting to send a templated email...")
    success = sender.send_templated_email(receiver, subject, "base_email.html", context)
    
    if not success:
        print("\nℹ️  Note: Email was not sent because credentials are not configured in settings.json.")
        print("Check logs to see the debug output and template rendering.")
    else:
        print("\n✅ Email sent successfully!")

if __name__ == "__main__":
    test_email_system()
