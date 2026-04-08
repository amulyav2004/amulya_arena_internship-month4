import sys
import time
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from system_monitor.monitor import SystemMonitor
from system_monitor.alerts import AlertSystem
from utils.logger import logger

def test_system_monitoring():
    # Lower thresholds to trigger alerts easily for demo
    monitor = SystemMonitor(thresholds={"cpu": 10.0, "memory": 10.0, "disk": 10.0})
    alert_system = AlertSystem()
    
    print("🚀 Starting System Monitor Test (3 cycles)...")
    
    for i in range(3):
        stats = monitor.get_system_stats()
        net_stats = monitor.get_network_stats()
        
        print(f"\n--- Cycle {i+1} ---")
        print(f"Time: {stats['timestamp']}")
        print(f"CPU: {stats['cpu_usage']}% | RAM: {stats['memory_usage']}% | Disk: {stats['disk_usage']}%")
        print(f"Uptime: {stats['uptime']}")
        print(f"Network Sent: {net_stats['bytes_sent']} | Recv: {net_stats['bytes_recv']}")
        
        alerts = monitor.check_alerts(stats)
        if alerts:
            print(f"Alerts Triggered: {len(alerts)}")
            alert_system.process_alerts(alerts)
        else:
            print("No alerts triggered.")
            
        time.sleep(2)

    print("\n✅ System Monitoring Test Complete.")

if __name__ == "__main__":
    test_system_monitoring()
