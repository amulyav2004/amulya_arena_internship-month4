import psutil
import platform
import time
from datetime import datetime
from utils.logger import logger

class SystemMonitor:
    def __init__(self, thresholds=None):
        self.thresholds = thresholds or {
            "cpu": 80.0,
            "memory": 80.0,
            "disk": 90.0
        }

    def get_system_stats(self):
        """Fetch current system performance metrics"""
        stats = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_usage": psutil.cpu_percent(interval=1),
            "memory_usage": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent,
            "uptime": self._get_uptime(),
            "boot_time": datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
        }
        return stats

    def _get_uptime(self):
        """Calculate system uptime"""
        uptime_seconds = time.time() - psutil.boot_time()
        days, rem = divmod(uptime_seconds, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, seconds = divmod(rem, 60)
        return f"{int(days)}d {int(hours)}h {int(minutes)}m"

    def check_alerts(self, stats):
        """Compare stats against thresholds and return triggered alerts"""
        alerts = []
        if stats["cpu_usage"] > self.thresholds["cpu"]:
            alerts.append(f"⚠️ High CPU Usage: {stats['cpu_usage']}%")
        
        if stats["memory_usage"] > self.thresholds["memory"]:
            alerts.append(f"⚠️ High Memory Usage: {stats['memory_usage']}%")
            
        if stats["disk_usage"] > self.thresholds["disk"]:
            alerts.append(f"⚠️ Low Disk Space: {stats['disk_usage']}% used")
            
        return alerts

    def get_network_stats(self):
        """Fetch network I/O stats"""
        net = psutil.net_io_counters()
        return {
            "bytes_sent": self._format_bytes(net.bytes_sent),
            "bytes_recv": self._format_bytes(net.bytes_recv),
            "packets_sent": net.packets_sent,
            "packets_recv": net.packets_recv
        }

    def _format_bytes(self, size):
        """Convert bytes to human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"
