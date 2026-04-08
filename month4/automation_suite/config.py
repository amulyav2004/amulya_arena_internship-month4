import json
import os
from pathlib import Path

class Config:
    def __init__(self, config_file=None):
        self.base_dir = Path(__file__).parent
        if config_file is None:
            self.config_path = self.base_dir / 'configs' / 'settings.json'
        else:
            self.config_path = Path(config_file)
            
        self.settings = self.load_defaults()
        self.load_config()

    def load_defaults(self):
        return {
            "file_organizer": {
                "watch_path": str(Path.home() / "Downloads"),
                "organized_path": str(Path.home() / "OrganizedFiles"),
                "categories": {
                    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
                    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
                    "Videos": [".mp4", ".avi", ".mov", ".wmv", ".flv"],
                    "Music": [".mp3", ".wav", ".aac", ".flac"],
                    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
                    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"]
                }
            },
            "web_scraper": {
                "user_agents": [
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36"
                ],
                "proxies": []
            },
            "email_automation": {
                "smtp_server": "smtp.gmail.com",
                "smtp_port": 587,
                "sender_email": "",
                "app_password": ""
            },
            "system_monitor": {
                "cpu_threshold": 80,
                "memory_threshold": 80,
                "disk_threshold": 90,
                "check_interval": 60
            }
        }

    def load_config(self):
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    user_settings = json.load(f)
                    self.deep_update(self.settings, user_settings)
            except Exception as e:
                print(f"Error loading config: {e}")
        else:
            self.save_config()

    def save_config(self):
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(self.settings, f, indent=4)

    def deep_update(self, base_dict, update_dict):
        for key, value in update_dict.items():
            if isinstance(value, dict) and key in base_dict:
                self.deep_update(base_dict[key], value)
            else:
                base_dict[key] = value

    def get(self, key, default=None):
        parts = key.split('.')
        data = self.settings
        for part in parts:
            if isinstance(data, dict):
                data = data.get(part)
            else:
                return default
        return data if data is not None else default

# Global instance
config = Config()
