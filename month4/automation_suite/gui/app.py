import customtkinter as ctk
import os
import sys
import threading
import time
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from config import config
from file_organizer.organizer import FileOrganizer
from system_monitor.monitor import SystemMonitor
from utils.logger import logger

# Fix for high DPI screens
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class AutomationApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🤖 Comprehensive Automation Suite")
        self.geometry("1100x700")

        # Configure grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Create sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(6, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Automation Suite", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.sidebar_button_1 = ctk.CTkButton(self.sidebar_frame, text="Dashboard", command=lambda: self.select_frame("dashboard"))
        self.sidebar_button_1.grid(row=1, column=0, padx=20, pady=10)

        self.sidebar_button_2 = ctk.CTkButton(self.sidebar_frame, text="File Organizer", command=lambda: self.select_frame("file"))
        self.sidebar_button_2.grid(row=2, column=0, padx=20, pady=10)

        self.sidebar_button_3 = ctk.CTkButton(self.sidebar_frame, text="Web Scraper", command=lambda: self.select_frame("web"))
        self.sidebar_button_3.grid(row=3, column=0, padx=20, pady=10)

        self.sidebar_button_4 = ctk.CTkButton(self.sidebar_frame, text="Email Automation", command=lambda: self.select_frame("email"))
        self.sidebar_button_4.grid(row=4, column=0, padx=20, pady=10)

        self.sidebar_button_5 = ctk.CTkButton(self.sidebar_frame, text="System Monitor", command=lambda: self.select_frame("system"))
        self.sidebar_button_5.grid(row=5, column=0, padx=20, pady=10)

        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=7, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Light", "Dark", "System"],
                                                                       command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=8, column=0, padx=20, pady=(10, 20))
        self.appearance_mode_optionemenu.set("Dark")

        # Initialize Logic Modules
        self.monitor = SystemMonitor()
        self.organizer = FileOrganizer(
            config.get("file_organizer.organized_path"),
            config.get("file_organizer.categories")
        )

        # Create main frames
        self.dashboard_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.file_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.web_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.email_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.system_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")

        # Initialize labels for frames
        self.setup_dashboard()
        self.setup_file_view()
        self.setup_web_view()
        self.setup_email_view()
        self.setup_system_view()

        # Select default frame
        self.select_frame("dashboard")
        
        # Start monitoring threads
        self.update_system_stats()

    def update_system_stats(self):
        """Periodically update the system monitoring labels"""
        stats = self.monitor.get_system_stats()
        if hasattr(self, 'cpu_label'):
            self.cpu_label.configure(text=f"CPU Usage: {stats['cpu_usage']}%")
            self.ram_label.configure(text=f"RAM Usage: {stats['memory_usage']}%")
            self.disk_label.configure(text=f"Disk Usage: {stats['disk_usage']}%")
            self.uptime_label.configure(text=f"Uptime: {stats['uptime']}")
        
        self.after(2000, self.update_system_stats)

    def select_frame(self, name):
        # Reset buttons (set to default color)
        # In a real app, you'd highlight the active button
        
        # Hide all frames
        self.dashboard_frame.grid_forget()
        self.file_frame.grid_forget()
        self.web_frame.grid_forget()
        self.email_frame.grid_forget()
        self.system_frame.grid_forget()

        # Show selected frame
        if name == "dashboard":
            self.dashboard_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "file":
            self.file_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "web":
            self.web_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "email":
            self.email_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "system":
            self.system_frame.grid(row=0, column=1, sticky="nsew")

    def setup_dashboard(self):
        label = ctk.CTkLabel(self.dashboard_frame, text="🚀 System Overview", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        info_box = ctk.CTkTextbox(self.dashboard_frame, width=600, height=300)
        info_box.pack(padx=20, pady=20)
        info_box.insert("0.0", "Welcome to the Unified Automation Suite.\n\n"
                               "System Status: ACTIVE\n"
                               "Uptime: 2 days, 4 hours\n"
                               "Tasks Completed Today: 45\n"
                               "Active Monitors: 3\n\n"
                               "Select a module from the sidebar to begin.")
        info_box.configure(state="disabled")

    def setup_file_view(self):
        label = ctk.CTkLabel(self.file_frame, text="📁 File Organizer", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        self.watch_path_entry = ctk.CTkEntry(self.file_frame, placeholder_text="Watch Directory Path", width=400)
        self.watch_path_entry.pack(pady=10)
        
        self.start_file_btn = ctk.CTkButton(self.file_frame, text="Start Monitoring", fg_color="green", hover_color="darkgreen")
        self.start_file_btn.pack(pady=10)

    def setup_web_view(self):
        label = ctk.CTkLabel(self.web_frame, text="🌐 Web Scraper", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        self.url_entry = ctk.CTkEntry(self.web_frame, placeholder_text="Target URL", width=400)
        self.url_entry.pack(pady=10)
        
        self.scrape_btn = ctk.CTkButton(self.web_frame, text="Start Scrape")
        self.scrape_btn.pack(pady=10)

    def setup_email_view(self):
        label = ctk.CTkLabel(self.email_frame, text="📧 Email Automation", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        self.email_entry = ctk.CTkEntry(self.email_frame, placeholder_text="Recipient Email", width=400)
        self.email_entry.pack(pady=10)
        
        self.send_email_btn = ctk.CTkButton(self.email_frame, text="Send Test Email")
        self.send_email_btn.pack(pady=10)

    def setup_system_view(self):
        label = ctk.CTkLabel(self.system_frame, text="🖥️ System Monitor", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        self.stats_container = ctk.CTkFrame(self.system_frame, width=500, height=300)
        self.stats_container.pack(pady=20, padx=20, fill="both", expand=True)

        self.cpu_label = ctk.CTkLabel(self.stats_container, text="CPU Usage: --%", font=ctk.CTkFont(size=18))
        self.cpu_label.pack(pady=10)

        self.ram_label = ctk.CTkLabel(self.stats_container, text="RAM Usage: --%", font=ctk.CTkFont(size=18))
        self.ram_label.pack(pady=10)

        self.disk_label = ctk.CTkLabel(self.stats_container, text="Disk Usage: --%", font=ctk.CTkFont(size=18))
        self.disk_label.pack(pady=10)

        self.uptime_label = ctk.CTkLabel(self.stats_container, text="Uptime: --", font=ctk.CTkFont(size=16))
        self.uptime_label.pack(pady=20)

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

if __name__ == "__main__":
    app = AutomationApp()
    app.mainloop()
