import psutil
import time

class SystemMonitor:
    def __init__(self):
        # Initial call to get a baseline
        psutil.cpu_percent(interval=None)
        
    def get_stats(self):
        """Returns a dictionary with CPU and RAM usage percentages."""
        cpu = psutil.cpu_percent(interval=None)
        ram = psutil.virtual_memory().percent
        return {
            "cpu": cpu,
            "ram": ram
        }

if __name__ == "__main__":
    monitor = SystemMonitor()
    while True:
        print(f"Stats: {monitor.get_stats()}")
        time.sleep(1)
