import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from utils.logger import logger

class FileWatchHandler(FileSystemEventHandler):
    def __init__(self, organizer):
        self.organizer = organizer

    def on_created(self, event):
        if not event.is_directory:
            logger.info(f"New file detected: {event.src_path}")
            # Give it a small delay to ensure the file is fully written/moved
            time.sleep(1) 
            self.organizer.organize_file(event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            logger.info(f"File moved into watch folder: {event.dest_path}")
            time.sleep(1)
            self.organizer.organize_file(event.dest_path)

class FolderWatcher:
    def __init__(self, watch_path, organizer):
        self.watch_path = watch_path
        self.organizer = organizer
        self.observer = Observer()

    def start(self):
        handler = FileWatchHandler(self.organizer)
        self.observer.schedule(handler, self.watch_path, recursive=False)
        self.observer.start()
        logger.info(f"Watcher started on: {self.watch_path}")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.observer.stop()
        self.observer.join()
        logger.info("Watcher stopped.")
