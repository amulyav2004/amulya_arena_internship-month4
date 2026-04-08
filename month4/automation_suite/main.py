import sys
import os
from pathlib import Path

# Add current directory to path so relative imports work
sys.path.append(str(Path(__file__).parent))

from config import config
from file_organizer.organizer import FileOrganizer
from file_organizer.watcher import FolderWatcher
from utils.logger import logger

def main():
    logger.info("Starting Automation Suite...")
    
    # Init File Organizer
    watch_path = config.get("file_organizer.watch_path")
    organized_path = config.get("file_organizer.organized_path")
    categories = config.get("file_organizer.categories")
    
    organizer = FileOrganizer(organized_path, categories)
    
    # Initial scan
    print(f"Starting initial scan of {watch_path}...")
    organizer.scan_and_organize(watch_path)
    
    # Start watcher
    print(f"Monitoring {watch_path} for new files...")
    watcher = FolderWatcher(watch_path, organizer)
    watcher.start()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nShutdown signal received.")
        sys.exit(0)
    except Exception as e:
        logger.critical(f"Suite crashed: {e}")
        sys.exit(1)
